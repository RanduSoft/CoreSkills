---
name: implement-ticket
description: Implement or fix one or more Jira or Linear tickets end to end, each in its own git worktree, by investigating the code, proposing how to solve each ticket and waiting for the user's pick, then building verified and app checked changes with one agent per ticket, then a PR per ticket with a watched review window, or a direct push in repos set to trunk based work. Use when the user shares ticket keys or links and wants them fixed, implemented, picked up or continued, a single ticket or a batch, like "fix ABC-123", "work on these tickets", "continue ABC-1" or "batch fix ABC-1 ABC-2"
---

# Implement ticket

One ticket or a batch, the flow is the same. The ticket says what to build, the code says how: each ticket gets investigated, the user picks the approach, then its own agent builds it in its own worktree. Agents run in parallel, and every ticket ends verified, as a PR handed to human review or, in trunk based repos, pushed straight to the base branch

