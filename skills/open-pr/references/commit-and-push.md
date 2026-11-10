# Commit and push

The one procedure for writing to a PR branch, used by `open-pr` and by the `watch-pr` comment agents. Run every command from the worktree, with paths quoted

The repo's own rules come first: `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING`, commit hooks, commitlint config and title checks in `.github/workflows`. Where they say something about commit style, commit size or squashing, follow them and skip the matching default below

## 1. Commit what belongs to the change

```bash
git status --porcelain
```

- Stage the files the change created or modified, untracked ones included
- Leave out build output, local config, secrets and demo assets. When a file's place isn't obvious, show it and ask, or in the background leave it out and report it
- Commit message: the repo's convention, otherwise `[<KEY>] <what the whole branch does>`, without the prefix when there's no ticket. On a branch that's already pushed, start from the current message (`git log -1 --format=%B "origin/<branch>"`) and update it to cover the whole branch
- Never pass `--no-verify`. When a hook fails, fix what it reports and commit again

## 2. Check what's already there

```bash
git fetch --prune origin
git rev-parse -q --verify "origin/<branch>"
gh pr view "<branch>" --json number,url,state,author
```

- No `origin/<branch>`: the branch was never pushed or was deleted after a merge, so skip the comparison below
