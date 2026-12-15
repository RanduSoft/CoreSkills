# Connecting a tracker

Show the user only the lines for their tracker and agent. After connecting, they restart the agent session so it loads the tools

## Through a company gateway

If the company runs Runlayer or another MCP gateway, connect JIRA or Linear from its catalog instead of directly. The gateway handles sign in and policy, and its dashboard shows the exact install command per agent. For Runlayer the CLI login is `uvx runlayer login --host <company Runlayer URL>`, which needs [uv](https://docs.astral.sh/uv/) (`brew install uv`), and the platform team knows the host

## Linear

- Claude Code: `claude mcp add --transport http linear https://mcp.linear.app/mcp`, then `/mcp` to sign in
- Codex: `codex mcp add linear --url https://mcp.linear.app/mcp`, then `codex mcp login linear`
- Claude apps: Settings, Connectors, Linear
- Anything else: add `https://mcp.linear.app/mcp` as a remote MCP server

## JIRA Cloud

- Claude Code: `claude mcp add --transport http atlassian https://mcp.atlassian.com/v2/mcp`, then `/mcp` to sign in
- Codex: `codex mcp add atlassian --url https://mcp.atlassian.com/v2/mcp`, then `codex mcp login atlassian`
- Claude apps: Settings, Connectors, Atlassian
- Cursor and VS Code: install Atlassian from the MCP marketplace

If sign in is refused, an Atlassian org admin has to allow the Rovo MCP server for the site

## JIRA Data Center or Server

The Atlassian server above is Cloud only. Self hosted JIRA needs a self hosted MCP server, like `sooperset/mcp-atlassian` with the JIRA URL and a personal access token. Check with the admin which one the company approves
