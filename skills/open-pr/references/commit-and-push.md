# Commit and push

The one procedure for writing to a PR branch, used by `open-pr` and by the `watch-pr` comment agents. Run every command from the worktree, with paths quoted

The repo's own rules come first: `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING`, commit hooks, commitlint config and title checks in `.github/workflows`. Where they say something about commit style, commit size or squashing, follow them and skip the matching default below

## 1. Commit what belongs to the change

```bash
git status --porcelain
```

