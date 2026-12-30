### Fixed

- Monitors: a crash or a text exit in a monitor script now exits 2 (error) instead of 1, which the workflows read as new content. One shared `run_main` helper with tests replaces three copies of the same wrapper, and the m365-drift and learnings-aggregator workflows now fail on any exit code other than 0 or 1 (N511). Plan 0024 row N515 struck: the issue-triage prompt change is tracked in that repository.
