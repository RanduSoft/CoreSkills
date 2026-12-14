---
name: ticket-tracker
description: Work out whether a ticket lives in Jira or Linear, find the MCP connection for it (direct, Claude connector or an enterprise gateway like Runlayer) and guide setup when none exists. Used by every skill that touches a ticket or a PRD before it does. Use directly when the user asks to connect, set up or check Jira or Linear access
---

# Ticket tracker

Settle two things before any ticket work: which tracker, and which tools reach it. Do it once per session and reuse the answer

## 1. Which tracker

Most people have one tracker connected, so this is usually instant. Take the first one that answers:

1. **The link says so**: `linear.app/...` is Linear, `*.atlassian.net/...` or another Jira URL is Jira. When that tracker isn't connected, go to setup instead of trying the other one
2. **Only one is connected**: that's the tracker
3. **The project says so**: a `Tracker:` line in `AGENTS.md` or `CLAUDE.md`, like `Tracker: Linear, team MOB` or `Tracker: Jira, acme.atlassian.net, project MOB`
4. **Ask**: both are connected and nothing above decided it, so ask "Jira or Linear?" once

When you had to ask, offer to add a `Tracker:` line to the project so the next session skips the question

## 2. Find the tools

Look at your available tools by what they do, not by server name. Claude connectors, gateways and clients rename servers, sometimes to a random id, and add prefixes or suffixes (`mcp__<server>__`, `__<hex>`), so match the tool part. Tools may also be hidden until searched for: search the tool catalog for "issue", "jira" and "linear" before deciding nothing is connected

- **Linear**: `get_issue`, `list_issues`, `save_issue` alongside Linear specific ones like `list_issue_statuses` or `list_cycles` (other servers also have a `get_issue`)
- **Jira**: `getJiraIssue`, `searchJiraIssuesUsingJql` (Atlassian), `jira_get_issue` (self hosted servers), `JIRA_*` (Composio), or anything containing `jira` or `atlassian`
- **Hidden behind a gateway**: when you see meta tools instead, search them for `jira` and `linear` before deciding nothing is connected. That means `discover` with `executeRead` and `executeWrite` (Atlassian), `search_tools` with `execute_tool` (Runlayer), `COMPOSIO_*` (Composio) or `portal_list_servers` (Cloudflare)

Nothing found but a config mentions the tracker (`.mcp.json`, `~/.claude.json`, `~/.cursor/mcp.json`, `~/.codex/config.toml`, `.vscode/mcp.json`, searched for server names only, since these files can hold tokens), with a `linear`, `atlassian` or `runlayer` entry, or a URL containing `/api/v1/proxy/`: it's set up but not signed in or not loaded. Tell the user to authenticate (`/mcp` in Claude Code) or restart the session, don't send them through setup again

## 3. Nothing connected

Ask which tracker the team uses if that's still open, and whether the company connects tools through an MCP gateway like Runlayer. Then give only the setup lines for that tracker, that agent and that route, from [references/setup.md](references/setup.md). Stop until it's connected, every ticket skill depends on it

For Jira, the Atlassian CLI `acli` is the fallback when the MCP is down or a single call fails, if `acli jira auth status` shows it signed in. When it isn't installed, offer to install it (`brew tap atlassian/homebrew-acli && brew install acli`, then `acli jira auth login --web`). It covers Jira Cloud only. Linear has no official CLI, so it needs the MCP. Mention the fallback once in the final report whenever it was used

## 4. Signed in as the right person

Before the first write in a session, read the current user from the tracker, through whichever path the writes will use, and compare it with the git `user.name` and `user.email` when git is set up. A matching name or email is enough, since work and personal emails often differ. The skills compare ticket assignees with this tracker user, never with git. Stop only when the account clearly belongs to someone else, and ask the user to sign in again, otherwise tickets get moved and assigned under another person's name

## 5. Working with the tracker

[references/operations.md](references/operations.md) maps each ticket operation to the Linear and Jira tools. Rules that apply everywhere:

- **Statuses differ per team**: Read the team's workflow (Linear statuses, Jira transitions for that issue) and pick by meaning: in progress, in review, done. When no review status exists, leave the ticket in progress and say so. Never invent a status
- **Jira needs a site**: Calls take a `cloudId`, and the site URL works in its place. Use the site from the ticket link, otherwise the one `getAccessibleAtlassianResources` returns, and ask only when there are several
- **Jira needs ids**: Transitions go by transition id and people by account id, so look them up first
- **Read freely, write deliberately**: Status changes, assignments and comments follow from what the calling skill does. Never delete tickets or comments unless the user asks
