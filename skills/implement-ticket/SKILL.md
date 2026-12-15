---
name: implement-ticket
description: Implement or fix one or more Jira or Linear tickets end to end, each in its own git worktree, by investigating the code, proposing how to solve each ticket and waiting for the user's pick, then building verified and app checked changes with one agent per ticket, then a PR per ticket with a watched review window, or a direct push in repos set to trunk based work. Use when the user shares ticket keys or links and wants them fixed, implemented, picked up or continued, a single ticket or a batch, like "fix ABC-123", "work on these tickets", "continue ABC-1" or "batch fix ABC-1 ABC-2"
---

# Implement ticket

One ticket or a batch, the flow is the same. Each ticket gets investigated in the code, the user picks the approach, then its own agent builds it in its own worktree. Agents run in parallel, and every ticket ends verified, as a PR handed to human review or, in trunk based repos, pushed straight to the base branch

The repo's own rules come first. Its `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING` and hooks override the defaults here wherever they say something, from commit style to how verification runs

Everything written along the way (commits, PR text, reports) stays succinct, with no filler and no em dashes

## 1. Preflight

- Resolve the tracker with the `ticket-tracker` skill
- Settle these from the user's message, then the repo (`AGENTS.md` or `CLAUDE.md`, CI config, package manifests, docs), and ask only for what's still unknown:

| Setting | Default |
| --- | --- |
| Workflow | `pr`. Use `trunk` only when `AGENTS.md` or `CLAUDE.md` says `Workflow: trunk` |
| Base branch | the repo's default branch |
| Verify commands | the build plus the tests, and lint only when the repo has a lint config or CI runs it |
| App check | `verify-change` for anything a user can see, skipped for changes with nothing to run |
| Related repos | when the ticket touches an API, the backend or frontend it talks to. Look in `AGENTS.md`, the repo's API docs, docker or compose files and package manifests before asking. Make sure a local folder is that repo and not another client. A remote gets a shallow clone in a temporary folder, at the version the app targets. Read only |
| Design | Figma, Sketch or other design links from the ticket, read through a design MCP when one is connected |
| Start status | the team's in progress status |
| End status | `pr`: the team's review status. `trunk`: the status the team set in `AGENTS.md`, otherwise ask |

- In the `pr` workflow, check gh now as `open-pr` describes, so a missing sign in doesn't block the PRs later
- When settings had to be worked out or asked for, offer to record them in `AGENTS.md` or `CLAUDE.md`, through a PR when the repo needs one for that file

## 2. Check who owns each ticket

Before any work, read each ticket's assignee and status, and compare the assignee with the tracker's current user. Take the first rule that matches:

1. **Assigned to someone else**: leave it alone. Don't move it, don't reassign it, tell the user. Take it over only when the user says so explicitly
2. **Already in review or done**: ask before working on it again
3. **Unassigned or the user's**: it goes on. Missing acceptance criteria are fine, the agent works from what the ticket says

Nothing moves in the tracker yet. Tickets get claimed once their approach is agreed in step 5

## 3. One worktree per ticket

Prepare the shared pieces here, from the main checkout, since parallel agents collide on them:

1. `git fetch --prune origin` once, then `git worktree prune`
2. Branch name: the repo's convention, otherwise the tracker's suggested name (Linear provides one), otherwise `<KEY>-<ticket title in lowercase kebab case>`. Also check `git branch --list "*<KEY>*"`, since a renamed ticket gives a new name to an old branch
3. Worktree folder: the agent's own worktree location when it has one (Claude Code uses `.claude/worktrees`), otherwise `../<repo folder>-<KEY>`
4. Create each worktree one after another:
   - It already exists in `git worktree list`: reuse it, and tell the agent it holds an earlier run's work
   - The branch exists but has no worktree: `git worktree add "<folder>" "<branch>"`
   - The branch is checked out somewhere else: stop and ask
   - Otherwise: `git worktree add -b "<branch>" "<folder>" "origin/<base>"`
5. Bootstrap each new worktree the way the repo's docs say: copy the ignored files the build needs from the main checkout (like `.env` or `Secrets.xcconfig`) and run the setup step (`npm ci`, `pod install` and the like), so builds and commit hooks work there
6. Give each agent its own simulator or emulator, dev server port and temporary folder for screenshots

Agents don't see this conversation, so every agent prompt below is self contained. Without subagents, do each step yourself, one ticket at a time, each still in its own worktree

## 4. Plan each ticket

Give each ticket a read only agent with a prompt built from [references/plan-agent.md](references/plan-agent.md), all at once in the background. A single small ticket can be planned inline. Each one investigates only what's close to the problem, in this repo, the related repos and the design, and returns where the change goes, the approaches with a recommendation, open questions, and whether the fix is obvious

A ticket covered by an ADR linked on it, or already discussed with `discuss-implementation` in this session, with an approach agreed, skips this step and the next for what's already decided

## 5. Agree the approach

- **Obvious fixes**: go ahead with the one approach, and list them for the user in one line each so nothing happens unseen
- **Everything else**: ask the user with the agent's question tool (`AskUserQuestion` in Claude Code), otherwise in chat, and wait. One question per ticket with its approaches as the options, the recommended one first, then one question per open question. Put a two line summary of where the change goes and the root cause in the question so it stands on its own. Batch tickets into as few rounds as the tool allows

Once the answers are in, claim each agreed ticket before building: assign it to the user and move it to the start status, in parallel across tickets. Look up the status or transition ids once per team or project and reuse them. If a move fails, report the error verbatim and leave that ticket out, the rest carry on. Tickets the user dropped at this step stay untouched

Then offer once to post each ticket's decision as a short comment on the ticket, so it lives in the tracker and not only in chat. Post only on a yes, and only on the user's own tickets

## 6. Build

Give each ticket an agent with a prompt built from [references/ticket-agent.md](references/ticket-agent.md), carrying the agreed approach and the answers. Start all of them at once, in the background. A single small ticket can be built inline. From here the flow runs to the PR without stopping, unless an agent finds the agreed approach can't work

## 7. Check every result

As each agent finishes, from its worktree:

- `git status --porcelain` and `git diff --stat "origin/<base>"` show changes only in files the ticket explains
- The full diff is sensible, complete and scoped to the ticket
- The verify commands passed
- The `verify-change` check passed, or the report says why it was skipped

Report each failure with its reason, never drop one silently. On a failed verification, show the output and ask how to proceed. When an agent stopped because the agreed approach can't work, show its reason and ask again with the question tool. Only passing tickets go on

## 8. Land the work

Every handoff carries the full [work context](references/work-context.md)

**`pr` workflow**: run `open-pr` for each passing worktree, in parallel. It commits, pushes, opens the PR and hands it to `watch-pr`, which ends by labelling the PR and moving the ticket to the end status. The worktrees stay for follow up work, list them in the report so they can be removed after the merge

**`trunk` workflow**: no PR and no review window. Land one worktree at a time, from inside it:

1. Commit anything left, following step 1 of `open-pr`'s [commit and push procedure](../open-pr/references/commit-and-push.md), and squash unless the repo prefers small commits
2. `git fetch origin "<base>"` and `git rebase "origin/<base>"`. On a conflict, abort, report the files, skip this ticket and carry on with the next
3. If the rebase brought in new commits, run the verify commands again
4. `git push origin "HEAD:<base>"`. When it's rejected because someone pushed meanwhile, go back to step 2 once, then stop and report
5. Move the ticket to the end status and comment on it with the commit link
6. From the main checkout, `git worktree remove "<folder>"` and `git branch -d "<branch>"`. When leftover files block the removal, list them and ask before forcing it

## 9. Report

| # | Ticket | Branch | PR or commit | Status |
| --- | --- | --- | --- | --- |
| 1 | ABC-123 | ABC-123-fix-login-timeout | #218 | In Progress |

In the `pr` workflow, as each watch window closes: the fixes pushed with their commit SHAs, the comments ignored, and confirmation that the label and the end status are set. From then on a human owns the PR: no chasing reviewers, no more status changes, no waiting for the merge

Also list tickets skipped because someone else owns them, tickets that hit a conflict, and offer each unrelated problem the agents found to `create-ticket`
