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
- Otherwise list what the remote has that you don't: `git log --format='%H %an' "HEAD..origin/<branch>"`. Commits that also appear in `git reflog --format=%H "<branch>"` are your own earlier versions, like a squash from a previous round, and are fine. Any other commit means someone else pushed, so stop and report, never overwrite it
- When the branch already has an open PR, update that one. When its author isn't the gh user (`gh api user --jq .login`), it's someone else's PR: stop unless the user explicitly asked to work on it

## 3. Catch up with the base

```bash
before=$(git merge-base HEAD "origin/<base>")
git rebase "origin/<base>"
```

On a conflict, note the files with `git diff --name-only --diff-filter=U`, then `git rebase --abort`. With the user present, resolve it together only when the right result is obvious. In the background, report the files and leave the branch as it was

## 4. Squash, unless the repo says otherwise

Default is one commit per PR, also after review fixes. Skip this when the repo prefers small commits, or when `git log --format='%an <%ae>' "origin/<base>..HEAD" | sort -u` shows another author

```bash
git merge-base --is-ancestor "origin/<base>" HEAD
git reset --soft "origin/<base>"
git commit -m "<message from step 1>"
```

The first command must succeed, otherwise the rebase didn't take and the reset would quietly undo work merged into the base: stop and report. Always rebase in step 3 before resetting here

## 5. Check and push

- `git diff --stat "origin/<base>"` lists only this change's files, and `git diff "origin/<base>"` shows no lines the change didn't make. Anything else, stop and report
- When `$before` differs from `git rev-parse "origin/<base>"`, the rebase brought in new commits: run the verify commands again
- Push:

```bash
git push --force-with-lease --force-if-includes -u origin "<branch>"
```

When the push is rejected, stop and report. Never fall back to `--force`
