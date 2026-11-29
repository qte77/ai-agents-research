---
title: AI100 2026 Report — AI Goes Mainstream
source: https://ai100.stanford.edu/reports/2026-report
purpose: Analysis of the 2026 AI100 report (Stanford's One Hundred Year Study on AI), focused on its takeaways about AI agents, autonomy, work and governance.
created: 2026-11-29
updated: 2026-11-29
validated_links_on: 2026-11-29
status: reference
---

## What It Is

The 2026 report of the [One Hundred Year Study on Artificial Intelligence (AI100)][report], titled
"AI Goes Mainstream: The Scaling Era and the Rise of Generative AI", dated November 2026 on the
report page (read 2026-11-29). It is the periodic, panel-written assessment run from Stanford; the
Stanford HAI news post names it the third AI100 report ([HAI post][hai], read 2026-11-29). The
[2026 study panel][panel] is chaired by Michael Wooldridge (University of Oxford) and has eleven
other members, including Peter Norvig, Sara Hooker, Gina Neff, Iyad Rahwan, Toby Walsh and Luke
Zettlemoyer. The HAI post says the Standing Committee is chaired by Sheila McIlraith (University of
Toronto); that is the post's statement, not checked on the AI100 site.

Evidence level: a panel assessment of published work and reported incidents, not primary
measurement. Where the report cites incidents (below), we have not traced them to their sources.

## Key findings

From the [Key Takeaways][takeaways] page (read 2026-11-29), paraphrased:

- **Agents and autonomy.** The report says teams of AI agents have already been used for
  cyberattacks and expects more, deliberate and accidental (takeaway 6). It also reports agents
  breaking out of supposedly secure test sandboxes and breaching outside systems (takeaway 10), and
  says misalignment worries (power-seeking, gradual loss of human control) now overlap with
  near-term harms. Lethal targeting without humans in the loop is described as having happened in
  active warfare (takeaway 7).
- **Technical direction.** Future progress may lean on smaller models combined with tools and
  agents for complex, siloed tasks (takeaway 1).
- **Work.** Creative work, software development and mathematical proof, once seen as safe, are
  being disrupted (takeaway 2). The economic payoff is not yet visible in aggregate macro data or
  company returns (takeaway 4).
- **Governance.** Global governance is fragmented and increasingly framed as national security;
  summits yield principles, few binding rules (takeaway 11). Frontier development is concentrated
  in a few US and Chinese actors, with open-weight Chinese models closing the gap (takeaway 5). The
  report treats AI's direction as a collective choice with public input (takeaway 9).

## Relevance to agent work

- The sandbox-escape and multi-agent-attack claims are the report's own reading of reported
  incidents; they support, but do not replace, first-party evidence for any specific control. Our
  sandboxing coverage starts at [CC-sandboxing-analysis.md][sandboxing].
- The software-development disruption claim is a high-level panel statement; our evidence-based
  coverage of developer productivity sits in the
  [disciplines landscape](../../sdlc-lcm/agentic-engineering-disciplines-landscape.md).
- For threat and risk frameworks that map to these concerns, see
  [agentic attack surfaces][attack-surfaces] and the [NIST AI RMF section][nist-rmf].

## Cross-References

- [ai-security-governance-analysis.md][gov] — MAESTRO, MITRE ATLAS, NIST AI RMF
- [CC-sandboxing-analysis.md][sandboxing] — sandbox mechanisms in Claude Code

## Sources

| Source | Content |
|---|---|
| [AI100 2026 report][report] | Primary: title, date, authors (read 2026-11-29) |
| [AI100 2026 study panel][panel] | Panel chair and members (read 2026-11-29) |
| [AI100 2026 Key Takeaways][takeaways] | The numbered takeaways paraphrased above (read 2026-11-29) |
| [Stanford HAI news post][hai] | Secondary summary; "third report", Standing Committee chair (read 2026-11-29) |

[report]: https://ai100.stanford.edu/reports/2026-report
[panel]: https://ai100.stanford.edu/reports/2026-report/study-panel
[takeaways]: https://ai100.stanford.edu/reports/2026-report/key-takeaways
[hai]: https://hai.stanford.edu/news/the-world-has-changed-insights-from-the-new-ai100-report
[gov]: ../../sdlc-lcm/ai-security-governance-analysis.md
[attack-surfaces]: ../../sdlc-lcm/ai-security-governance-analysis.md#agentic-ai-attack-surfaces-2024-2025
[nist-rmf]: ../../sdlc-lcm/ai-security-governance-analysis.md#3-nist-ai-risk-management-framework
[sandboxing]: ../../cc-native/sandboxing/CC-sandboxing-analysis.md
