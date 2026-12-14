# Installing the better tools

Offer these once, when only the command line is left. Restart the agent session after adding an MCP

## MobileBuildMCP (iOS, formerly XcodeBuildMCP)

Builds, runs, takes screenshots and records simulators, and drives the UI through AXe, which it bundles. Needs Xcode 16 or later

- Claude Code: `claude mcp add MobileBuildMCP -- npx -y mobilebuildmcp@latest mcp`
- Codex: `codex mcp add MobileBuildMCP -- npx -y mobilebuildmcp@latest mcp`
- Without Node: `brew tap getsentry/xcodebuildmcp && brew install mobilebuildmcp`

Its UI automation tools may need turning on in its config. https://github.com/getsentry/MobileBuildMCP

## AXe (iOS)

A command line tool that drives simulators through the accessibility tree, for agents without MobileBuildMCP

- Install: `brew install cameroncooke/axe/axe`
- Read the screen: `axe describe-ui --udid "<udid>"`
- Tap: `axe tap --label "Done" --udid "<udid>"` or `axe tap --id SaveButton --udid "<udid>"`

## Device MCP (iOS, Android, real devices)

A Mac app that drives simulators, emulators and connected devices. Needs macOS 26 or later

- Install: `brew install --cask device-mcp`
- Turn on Settings, MCP, Enable MCP Server in the app
- Claude Code: `claude mcp add --scope user device-mcp -- "/Applications/Device MCP.app/Contents/MacOS/device-mcp"`

https://devicemcp.ai
