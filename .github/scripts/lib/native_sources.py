"""Pure extractors + GraphQL-response navigation for native-sources-monitor.py.

No HTTP / os.environ / sys.exit here (the entry script does the fetching), so the
HTML/JSON parsing is unit-testable.
"""
from __future__ import annotations

import re
from collections.abc import Callable

# Reason: xml.etree.ElementTree.fromstring parses a first-party Anthropic feed
# (claude.com/changelog/rss.xml) fetched over HTTPS in CI, not arbitrary input;
# stdlib is the repo convention (CONTRIBUTING.md) and the parser resolves no
# external entities, as in lib/changelog.py.
import xml.etree.ElementTree as ET

from .monitor_utils import strip_html_noise


def extract_blog_entries(html: str) -> list[dict[str, str]]:
    """Extract Anthropic /news blog links from HTML (deduped by URL, single pass)."""
    clean = strip_html_noise(html)
    seen: set[str] = set()
    entries: list[dict[str, str]] = []
    for match in re.finditer(r'<a[^>]+href="(/news/[^"]+)"[^>]*>(.*?)</a>', clean, re.DOTALL):
        title = re.sub(r"<[^>]+>", "", match.group(2)).strip()
        url = f"https://www.anthropic.com{match.group(1)}"
        if not title or len(title) < 5 or url in seen:
            continue
        seen.add(url)
        entries.append({"name": title, "url": url, "description": title, "heading": "Anthropic Blog"})
    return entries


def extract_rss_items(xml: str, heading: str) -> list[dict[str, str]]:
    """Extract RSS 2.0 items (title + link) deduped by URL.

    Raises ParseError on malformed XML and ValueError on XML that isn't RSS, so the
    monitor reports a failed fetch instead of saving an empty seen state.
    """
    root = ET.fromstring(xml)
    if root.tag != "rss" or root.find("channel") is None:
        raise ValueError(f"not an RSS 2.0 feed (root <{root.tag}>)")
    seen: set[str] = set()
    entries: list[dict[str, str]] = []
    for item in root.iter("item"):
        title = (item.findtext("title") or "").strip()
        url = (item.findtext("link") or "").strip()
        if not title or not url or url in seen:
            continue
        seen.add(url)
        entries.append({
            "name": title,
            "url": url,
            "description": (item.findtext("pubDate") or "").strip(),
            "heading": heading,
        })
    return entries


def extract_issues(json_pages: list[list[dict]]) -> list[dict[str, str]]:
    """Extract entries from GitHub REST Issues API response pages (skipping PRs)."""
    return [
        {
            "name": issue.get("title", ""),
            "url": issue.get("html_url", ""),
            "description": (issue.get("body") or "")[:200],
            "heading": "GitHub Issues (enhancement)",
        }
        for page in json_pages
        for issue in page
        if "pull_request" not in issue
    ]


def extract_discussions(nodes: list[dict]) -> list[dict[str, str]]:
    """Extract entries from GitHub GraphQL Discussions response nodes."""
    return [
        {
            "name": node.get("title", ""),
            "url": node.get("url", ""),
            "description": (node.get("body") or "")[:200],
            "heading": f"GitHub Discussions ({node.get('category', {}).get('name', 'feature-request')})",
        }
        for node in nodes
    ]


def feature_category_id(graphql_data: dict | None) -> str | None:
    """Pick the 'feature' discussion category id from a categories GraphQL response."""
    if graphql_data is None:
        return None
    categories = (
        graphql_data.get("data", {}).get("repository", {})
        .get("discussionCategories", {}).get("nodes", [])
    )
    for cat in categories:
        if "feature" in cat.get("name", "").lower():
            return cat["id"]
    return None


def discussion_page(graphql_data: dict | None) -> tuple[list[dict], dict]:
    """Extract ``(nodes, pageInfo)`` from a discussions GraphQL response."""
    if graphql_data is None:
        return [], {}
    discussions = (
        graphql_data.get("data", {}).get("repository", {}).get("discussions", {})
    )
    return discussions.get("nodes", []), discussions.get("pageInfo", {})


def collect_pages_since(
    fetch_page: Callable[[str], tuple[list[dict], str | None]],
    first_url: str,
    cutoff: str,
    max_pages: int,
) -> tuple[list[list[dict]], bool]:
    """Follow ``next`` links until a page holds an item created before ``cutoff``.

    ``fetch_page(url)`` returns ``(items, next_url)``; items are newest first and carry
    an ISO-8601 UTC ``created_at`` (GitHub's ``...Z`` form compares as text). Returns
    ``(pages, truncated)``: ``truncated`` is True when ``max_pages`` ran out while a
    next page still existed inside the window, so issues may have been skipped.
    """
    pages: list[list[dict]] = []
    url: str | None = first_url
    while url is not None:
        if len(pages) == max_pages:
            return pages, True
        items, url = fetch_page(url)
        pages.append(items)
        if not items or min(i.get("created_at") or "" for i in items) < cutoff:
            break
    return pages, False
