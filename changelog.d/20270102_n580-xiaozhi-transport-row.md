### Added

- Agent transports landscape: a row for MCP over WebSocket or MQTT to a microcontroller (XiaoZhi firmware, the device is the MCP server; accepts protocol versions 2024-11-05 and 2026-07-28, its protocol doc reports hardware tests only for the older, in our reading), with sources.

### Changed

- Human-agent interfaces landscape, XiaoZhi: on-device echo cancellation narrowed to ESP32-S3, ESP32-P4 and ESP32-S31 boards whose codec supplies a playback reference.
