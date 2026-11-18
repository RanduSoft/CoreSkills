---
name: open-pr
description: Commit and open a GitHub pull request with the gh CLI, titled after its Jira or Linear ticket, with a Purpose, Implementation, Demo and Ticket body and screenshots or recordings uploaded, then hand it to watch-pr. Use when the user asks to open, create or raise a PR, or to send work for review. Also called by implement-ticket for each ticket in repos that work through PRs
---

# Open PR

The repo's own rules come first. Its `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING`, PR template and commit hooks override the defaults here wherever they say something

When `implement-ticket` calls this, it passes the full [work context](../implement-ticket/references/work-context.md). Work inside that worktree and don't ask again for what it passed. Run on its own, take the verify commands from `AGENTS.md` or `CLAUDE.md`, then the CI config, and ask only when they're still unclear

