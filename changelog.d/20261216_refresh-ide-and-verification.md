### Fixed

- Output verification: a plan can be checked with a `PreToolUse` hook on `ExitPlanMode`, and exit code 2 is described separately for `PostToolUseFailure`, `Notification` and `WorktreeRemove`. IDE protocol: the port range, the lock file's place with `CLAUDE_CONFIG_DIR`, and the two tools Claude can use; an unsupported directory permission was removed. CONTRIBUTING lists every check that `make lint` runs.
