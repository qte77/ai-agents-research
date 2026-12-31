### Changed

- Monitors: the community and CC-native monitors now count an entry as already covered when its link is a GitHub repository page cited in the docs folder; entries without such a link keep the keyword-overlap test. Issue, pull request and discussion pages never count as their repository (N516).
- Monitors: the weekly GitHub trending report marks repositories already cited under `docs/` (plans left out) with "(in docs)". Marking only: no row is dropped and the exit code is unchanged. New `--docs-dir` option, default `docs` (N516).
