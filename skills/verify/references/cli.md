# Command line fallback

For when no MCP is available. Quote every path, they may contain spaces

## iOS simulator

```bash
xcrun simctl list devices available
xcrun simctl boot "<udid>"
