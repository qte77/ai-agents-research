### Changed

- Monitors: the community and CC-native monitors now count an entry as already covered when its link is a GitHub repository root cited in the monitor's docs folder (`docs/cc-community/` or `docs/cc-native/`); other entries keep the keyword-overlap test. An issue, pull request or discussion page never stands for its repository, whether it is the entry or the docs citation, and an entry linking a path inside a repository is a lead of its own (N516).
- Monitors: the weekly GitHub trending report marks repositories already cited under `docs/` (plans left out) with "(in docs)". Marking only: no row is dropped and the exit code is unchanged. New `--docs-dir` option, default `docs` (N516).
