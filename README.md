<h1><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/hero-dark.svg"><img alt="CoreSkills, AI agent skills for the software development lifecycle (AI-SDLC)" src=".github/assets/hero-light.svg" width="100%"></picture></h1>

<p align="center"><a href="#why">Why</a> · <a href="#proven-in-production">Proven in production</a> · <a href="#how-teams-use-it">How teams use it</a> · <a href="#getting-started">Getting started</a> · <a href="#skills">Skills</a> · <a href="#models">Models</a> · <a href="#license">License</a></p>

Once a product decision is made, each skill takes the work one step further until it's done

- Every step has its own skill: product decision, design review, ticket, scope, code, verification, pull request, review
- Each skill picks up where the previous one stopped, and teams can swap or extend any of them
- Plain Markdown that teams edit for their own repos, with no CLIs or hooks to remove later
- One command installs them into Claude Code, Codex, Cursor and other agents

<a name="why"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/why-dark.svg"><img alt="Why" src=".github/assets/why-light.svg" width="100%"></picture>

AI frameworks are sets of prompts, often bundled with CLIs and git hooks that a repo then depends on. Good results with AI come from people who know how to use it, guardrails in each repo and a shared process

- Mobile, backend and frontend teams build, test and release differently, so one framework can't fit all of them
- Tests, linters, CI and `AGENTS.md` files are what keep an agent from breaking things
- Overlapping instruction files confuse agents and fill up their context
- An agent loads a skill only when the task needs it, so it reads less and AI costs stay low
- Skills are plain files that a team can edit or delete at any time
- New models arrive every few months, and updating a skill for one takes minutes
- A well written Jira or Linear ticket works as the spec for every role

CoreSkills standardizes the process around the tracker and leaves each team free to adapt the skills

<a name="proven-in-production"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/proven-in-production-dark.svg"><img alt="Proven in production" src=".github/assets/proven-in-production-light.svg" width="100%"></picture>

We've worked this way daily at [RanduSoft](https://randusoft.ro) for the past 11 months, reshaping the workflow almost every week. In that time it shipped 20+ new iOS apps, 5+ native Android ports, regular updates to 60+ mobile apps, and web apps and games for mobile, desktop and the web. This repo is newer: it turns that workflow into generic skills any team can adopt

<a name="how-teams-use-it"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/how-teams-use-it-dark.svg"><img alt="How teams use it" src=".github/assets/how-teams-use-it-light.svg" width="100%"></picture>

Each team adds its own skills on top of these, and each repo adds its conventions in `AGENTS.md` or `CLAUDE.md`. Whatever a repo's rules say about commits, PRs, builds or tests wins over the skills' defaults, so a mobile team and a backend team can work in different ways from the same base

<a name="getting-started"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/getting-started-dark.svg"><img alt="Getting started" src=".github/assets/getting-started-light.svg" width="100%"></picture>

1. Get an agent: [Claude Code](https://code.claude.com/docs/en/overview) in the terminal or the [Claude desktop app](https://claude.com/download), [Codex](https://github.com/openai/codex) or its [desktop app](https://developers.openai.com/codex/app), or [T3 Code](https://t3.codes)
2. Install the [GitHub CLI](https://cli.github.com) with [Homebrew](https://brew.sh) and log in to GitHub:

   ```bash
   brew install gh && gh auth login
   ```

3. Install the skills for all of your projects:

   ```bash
   gh skill install RanduSoft/CoreSkills --all --scope user
   ```

4. In your project, type `connect Jira` or `connect Linear`, then paste a ticket link and ask the agent to fix it

Describe what you want and the agent picks the skill:

| You want to | Type something like |
| --- | --- |
| Understand a ticket | "what's ABC-123 about?" |
| Get it done | "fix ABC-123" or "work on ABC-123 and ABC-124" |
| Report a bug | "file a bug: the login button does nothing on iPad" |
| Check a change | "test this in the simulator" |

The skills offer to install anything else they need, like Xcode or Android Studio tools for the simulator check, or the Atlassian CLI as a Jira fallback

To share the skills with a team, install them with `--scope project` and commit them through review like any other change. `--agent` skips the agent question, behind a firewall `gh skill install ./CoreSkills --from-local --all` works from a clone, and `gh skill update --all` updates them. `gh skill` is still in preview, so its flags may change

<a name="skills"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/skills-dark.svg"><img alt="Skills" src=".github/assets/skills-light.svg" width="100%"></picture>

Each skill does one job and hands the work to the next, and each one also works on its own

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/workflow-dark.svg"><img alt="How the skills connect, from a product decision to human review" src=".github/assets/workflow-light.svg" width="100%"></picture></p>

| Skill | Does | Steps |
| --- | --- | --- |
| [`product-decision`](skills/product-decision/SKILL.md) | Checks a PRD with the product owner and settles its open questions | gather the PRD → check the minimum → pressure test → you decide → record |
| [`design-review`](skills/design-review/SKILL.md) | Drafts handoff notes on the Figma frames and checks the design against its PRD | handoff notes, PRD changes, coverage or tickets, each on its own |
| [`create-ticket`](skills/create-ticket/SKILL.md) | Files a ticket from the team's template, assigned to you | find the project → check duplicates → draft → you confirm |
| [`discuss-ticket`](skills/discuss-ticket/SKILL.md) | Scopes a ticket with you before any code changes | read the ticket → read the code → brief → discuss |
| [`implement-ticket`](skills/implement-ticket/SKILL.md) | Takes one or more tickets to a verified PR, one agent per ticket | claim → plan → you pick → build → verify → PR |
| [`verify`](skills/verify/SKILL.md) | Tests the change in a simulator, emulator or browser | pick the target → run → test around the change → screenshots |
| [`open-pr`](skills/open-pr/SKILL.md) | Opens the PR in the team format, with screenshots | commit → rebase → squash → push → open |
| [`watch-pr`](skills/watch-pr/SKILL.md) | Handles the first 10 minutes of review | sweep → judge each comment → fix or ignore → label |
| [`ticket-tracker`](skills/ticket-tracker/SKILL.md) | Connects Jira or Linear, directly or through a gateway | detect → connect → check the account |

`implement-ticket` moves tickets to in progress, `watch-pr` moves them to review, and a person closes them. In repos set to `Workflow: trunk`, `implement-ticket` pushes straight to the base branch instead of opening a PR. Tickets assigned to someone else are never touched

<a name="models"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/models-dark.svg"><img alt="Models" src=".github/assets/models-light.svg" width="100%"></picture>

Optimized for and tested with

- Claude Opus 5.5 (High)
- Claude Fable 5.2 (High, Medium)

Also working with any other AI agent models and harnesses but might require different optimizations made

Built and tested on macOS. Linux should work as is, Windows takes more setup

<a name="license"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/license-dark.svg"><img alt="License" src=".github/assets/license-light.svg" width="100%"></picture>

[MIT](LICENSE)
