### Added

- The doc graph JSON now carries a `schema_version` and is described by `docs/schema/doc-graph.schema.json`; `build-doc-graph.py` validates it before writing and exits 1 on a dangling edge, an unknown doc type or hub state, a duplicate id or a wrong version. The idea of checking the graph's contract at build time came from [GeoLibre](https://github.com/opengeos/GeoLibre).
