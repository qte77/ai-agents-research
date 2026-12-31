### Changed

- PR link checks test only the external URLs a change adds to Markdown files, so a link already on main that CI runners cannot reach no longer fails an unrelated PR; the internal-link check and the full run on a setup change stay (N547)
