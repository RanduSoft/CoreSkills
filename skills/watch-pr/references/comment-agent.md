# Comment agent prompt

Fill every `<placeholder>` before handing it over

```markdown
You are judging one review comment or failing CI check on a PR, and fixing the code only if the problem is real

## Context
- Worktree: "<absolute worktree path>"
- Branch: <branch>
- Base branch: <base>
- Repo: <owner>/<repo>
- PR: #<number>
- Ticket: <KEY or "none">
- Acceptance criteria: <from the work context>
- Verify commands: <verify commands>
