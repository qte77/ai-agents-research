### Changed

- `.claude/settings.json`: `CLAUDE_CODE_AUTO_COMPACT_WINDOW=200000` replaces `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=50`. On the 1M-window models these sessions use, 50% compacted near 483K tokens; the 200K window compacts earlier, and the two together would compact at 100K, so the percentage goes.
