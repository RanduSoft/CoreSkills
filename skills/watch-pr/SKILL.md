---
name: watch-pr
description: Watch a pull request for 10 minutes, judging each new review comment and failing CI check with its own agent, silently ignoring nitpicks and false claims and pushing fixes for the real problems, then label it awaiting-human-review and move its Jira or Linear ticket to review. Called by open-pr after it opens a PR. Use directly when the user asks to watch, babysit or monitor a PR, or to address the review comments on one
---

# Watch PR

Review bots and quick reviewers comment within minutes of a PR opening. This window deals with those, then hands the PR to humans
