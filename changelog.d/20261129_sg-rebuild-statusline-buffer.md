### Changed

- `CC-official-plugins-landscape.md`: the security-guidance bootstrap skips the venv when the hooks' Python already has the SDK, and rebuilds a working venv when its 10 s import check fails or times out; a 21:04–21:08 UTC rebuild under high disk I/O pressure, observed.
- `docs/cc-native/examples/statusline.sh`: free context is measured to the autocompact trigger, about 33K tokens below the auto-compact window (`CLAUDE_CODE_AUTO_COMPACT_WINDOW`, 100K minimum, capped at the context size), replacing the fixed 16.5% buffer.
