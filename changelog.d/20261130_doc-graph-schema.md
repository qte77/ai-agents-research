### Added

- The doc graph JSON now carries a `schema_version` and is described by `docs/schema/doc-graph.schema.json`; `build-doc-graph.py` validates it before writing and exits 1 on a dangling edge, unknown kind, duplicate id or wrong version. Adapted from the typed-port graph checks in [GeoLibre](https://github.com/opengeos/GeoLibre).
