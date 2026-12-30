### Fixed

- Monitors: one shared `neutralise_cell` helper now turns third-party text in monitor report tables into a code span, so a crafted title or description can't ping users, reference issues or add links or HTML. The shared report table used to keep mentions and issue references live. The arXiv index neutralises a title, summary, method or finding only when it holds such markup, and links a paper only when its id is an arXiv id (N512).
