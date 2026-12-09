### Changed

- CONTRIBUTING and the adding-research-source skill run the estate fetch tools with `uv run --project <clone>` instead of `--directory`, so relative output paths no longer land in the tool's clone (follows qte77/polyfetch-scrape#327).
