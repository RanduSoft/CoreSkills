---
name: open-pr
description: Commit and open a GitHub pull request with the gh CLI, titled after its Jira or Linear ticket, with a Purpose, Implementation, Demo and Ticket body and screenshots or recordings uploaded, then hand it to watch-pr. Use when the user asks to open, create or raise a PR, or to send work for review. Also called by implement-ticket for each ticket in repos that work through PRs
---

# Open PR

The repo's own rules come first. Its `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING`, PR template and commit hooks override the defaults here wherever they say something

When `implement-ticket` calls this, it passes the full [work context](../implement-ticket/references/work-context.md). Work inside that worktree and don't ask again for what it passed. Run on its own, take the verify commands from `AGENTS.md` or `CLAUDE.md`, then the CI config, and ask only when they're still unclear

Run on its own, it only works on the user's own branch and tickets. When the branch's open PR was opened by someone else, or the ticket is assigned to someone else, say so and stop unless the user explicitly asked to work on it

Everything written here stays succinct, with no filler, no em dashes and no periods at the end of sentences

## 1. Check gh

Run `gh auth status`:

- **Not installed**: offer to install it with `brew install gh`, and run that on a yes. Without Homebrew, point to https://cli.github.com
- **Not signed in**: sign in is interactive, so the user runs `gh auth login` themselves (`! gh auth login` from Claude Code), picking their company's GitHub when it asks, then the browser login. Check again after
- **Remote not on GitHub**: say this skill covers GitHub only and stop

## 2. Get the ticket

A PR needs a ticket by default. Take it from the caller, the conversation, the branch name or the commits, and fetch it with the `ticket-tracker` skill for its key, title and link. When none turns up, ask for one or offer to file it with `create-ticket`, and go without only when the user says there is none

## 3. Branch, commit and push

On the base branch, create a branch first: the repo's naming convention, otherwise the tracker's suggested name, otherwise `<KEY>-<ticket title in lowercase kebab case>`

Then follow [references/commit-and-push.md](references/commit-and-push.md). It commits everything that belongs to the change, stops when someone else pushed to the branch, finds an existing PR, rebases, squashes when the repo doesn't say otherwise, and pushes safely. When it finds an open PR, update that PR in step 7 instead of creating one

## 4. Title

The repo's convention when it has one, including title checks in `.github/workflows`, otherwise:

- **With a ticket**: `[<KEY>] <ticket title>`, the title as the tracker has it, like `[ABC-123] Use Xcode 26.5 in iOS workflows`. Swap curly quotes for straight ones
- **Without**: a specific title that says what changed, like `Build iOS workflows with Xcode 26.5`

## 5. Body

The repo's PR template when it has one, filled in properly. Otherwise these sections in this order, and nothing else:

```markdown
# Purpose
<why the change exists and what it achieves, one short paragraph>

# Implementation
<what changed and how>

# Demo
<screenshots or recordings, only when there are some>

# Ticket
[<KEY>](<ticket URL>)
```

- **Purpose**: the reason and the outcome, in your own words
- **Implementation**: the approach and the decisions a reviewer with the diff open needs. List files when one change spans several of them. Say what was deliberately left alone when a reviewer would wonder. Call out anything risky
- **Demo**: only for screenshots or recordings made during this work, usually by `verify`
- **Ticket**: only when there is a ticket

[references/example.md](references/example.md) shows a finished body

## 6. Demo assets

`gh pr create --attach` and `gh pr edit --attach` upload images and videos and point body references at the uploads. If `gh pr create --help` doesn't mention `--attach`, gh is too old: offer `brew upgrade gh`. If the user declines, leave `# Demo` out and tell them which files to drag into the PR on GitHub

- Put copies of the assets and the body file in one temporary folder outside the repo. Never commit them
- Reference each asset in `# Demo` by filename, one per line, like `![Login error state](login-error.png)`. Videos go the same way with empty alt text, like `![](checkout-flow.mp4)`
- Pass every asset with `--attach`, up to 50 per command
- gh appends any attachment the body doesn't reference to the end of the body, and still opens the PR if some uploads fail, exiting with an error. So afterwards read the body with `gh pr view --json body`, fix its layout with `gh pr edit --body-file` if needed, and tell the user about failed uploads

## 7. Open it

- New PR: `gh pr create --base "<base>" --title "<title>" --body-file "<file>"`, plus an `--attach` for each demo asset
- Existing PR: `gh pr edit "<number>" --title "<title>" --body-file "<file>"` with the same attachments
- Open as a draft when the work is incomplete or the user asks for one
- Add reviewers and labels only when the user names them or the repo defines them

## 8. Link the ticket

- Linear attaches the PR on its own when the branch name or title contains the issue key, if the team has the GitHub integration
- Jira shows it under Development when the key is in the branch, title or a commit and the integration is installed
- If the link didn't attach and the ticket is the user's, comment on the ticket with it. Leave the status alone, `watch-pr` moves it at the end of its window

## 9. Watch it

Share the PR link, then hand the PR to the `watch-pr` skill with the work context, including the PR number and whether this run created the PR or updated an existing one. It runs in the background, so other work carries on
