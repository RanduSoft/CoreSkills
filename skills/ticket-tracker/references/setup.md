# Connecting a tracker

Show the user only the lines for their tracker and agent. After connecting, they restart the agent session so it loads the tools

## Through a company gateway

If the company runs Runlayer or another MCP gateway, connect Jira or Linear from its catalog instead of directly. The gateway handles sign in and policy, and its dashboard shows the exact install command per agent. For Runlayer the CLI login is `uvx runlayer login --host <company Runlayer URL>`, which needs [uv](https://docs.astral.sh/uv/) (`brew install uv`), and the platform team knows the host

## Linear

