<h1><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/hero-dark.svg"><img alt="CoreSkills, AI agent skills for the whole SDLC. Standardize the process, not the tools" src=".github/assets/hero-light.svg" width="100%"></picture></h1>

<p align="center"><a href="#skills">Skills</a> · <a href="#why">Why</a> · <a href="#proven-in-production">Proven in production</a> · <a href="#getting-started">Getting started</a> · <a href="#how-teams-use-it">How teams use it</a> · <a href="#models">Models</a> · <a href="#license">License</a></p>

Everything you need to ship a product decision to production in a safe, structured way across the entire team. Adapted for Backend, Frontend, Mobile or anything in between. Light and easy to adopt company-wide

- Every step has its own skill: product decision, design handoff, implementation plan, ticket, code, verification, pull request, review
- Each skill picks up where the previous one stopped, and teams can swap or extend any of them
- Plain Markdown that teams edit for their own repos, with no CLIs or hooks to remove later
- One-command install and update for any agent and harness

<a name="skills"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/skills-dark.svg"><img alt="Skills" src=".github/assets/skills-light.svg" width="100%"></picture>

Each skill does one job and hands the work to the next, and each one also works on its own

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/workflow-dark.svg"><img alt="How the skills connect, from a product decision to human review" src=".github/assets/workflow-light.svg" width="100%"></picture></p>

| Skill | Does | Steps |
| --- | --- | --- |
| [`product-decision`](skills/product-decision/SKILL.md) | Checks a PRD with the product owner and settles its open questions | gather the PRD → check the minimum → pressure test → you decide → record |
| [`design-handoff`](skills/design-handoff/SKILL.md) | Drafts handoff notes on the Figma frames and checks the design against its PRD | handoff notes, PRD changes, coverage or tickets, each on its own |
| [`discuss-implementation`](skills/discuss-implementation/SKILL.md) | Settles how to build it with you and records lasting decisions as an ADR in Confluence | read the input → read the code → brief → you decide → ADR when needed |
| [`create-ticket`](skills/create-ticket/SKILL.md) | Files a ticket from the team's template, assigned to you | find the project → check duplicates → draft → you confirm |
| [`implement-ticket`](skills/implement-ticket/SKILL.md) | Takes one or more tickets to a verified PR, one agent per ticket | claim → plan → you pick → build → verify → PR |
| [`verify-change`](skills/verify-change/SKILL.md) | Tests the change in a simulator, emulator or browser | pick the target → run → test around the change → screenshots |
| [`open-pr`](skills/open-pr/SKILL.md) | Opens the PR in the team format, with screenshots | commit → rebase → squash → push → open |
| [`watch-pr`](skills/watch-pr/SKILL.md) | Handles the first 10 minutes of review | sweep → judge each comment → fix or ignore → label |

`implement-ticket` moves tickets to in progress, `watch-pr` moves them to review, and a person closes them. In repos set to `Workflow: trunk`, `implement-ticket` pushes straight to the base branch instead of opening a PR. Tickets assigned to someone else are left alone unless you hand them over

### Utilities

On-demand helpers outside the main flow. Run them whenever you need them. The other skills also call `ticket-tracker` on their own whenever they need JIRA or Linear

| Skill | Does | Steps |
| --- | --- | --- |
| [`ticket-tracker`](skills/ticket-tracker/SKILL.md) | Connects JIRA or Linear, directly or through a gateway | detect → connect → check the account |
| [`recap`](skills/recap/SKILL.md) | Recaps what you got done for a standup or a retro, from GitHub, JIRA or Linear and Slack | pick the window → gather → group → HTML page or table |

<details>
<summary><b>What the skills do on their own</b></summary>

| Skill | Reads | Writes | Asks you first |
| --- | --- | --- | --- |
| `product-decision`, `design-handoff` | Confluence PRDs, Figma files and comments | Comments on the PRD page, notes on Figma frames | Every comment, every Figma note, and any PRD edit, which only its owner can make |
| `discuss-implementation` | Tickets, PRDs, the code, related repos, earlier ADRs | ADR pages in Confluence, ticket comments and links | Every ADR and comment before it's published |
| `create-ticket` | The tracker, the code | New tickets | Every draft, unless you gave everything and said create it |
| `implement-ticket` | Tickets, the code, related repos, designs | Worktrees, commits, ticket status and assignee | The approach for every ticket that isn't an obvious fix, and before touching tickets in review or owned by others |
| `verify-change` | The running app and its logs | Screenshots in a temporary folder | Installing a missing tool |
| `open-pr` | The branch and the ticket | Commits, pushes, the PR, a ticket comment | Files that may not belong in the change, and installing gh |
| `watch-pr` | PR comments and CI results | Fix commits, a label, the ticket status | Creating the label |
| `ticket-tracker` | MCP config, for server names only | Nothing | Installing the Atlassian CLI |
| `recap` | Your PRs, reviews, commits, tickets and Slack threads | A report file in a temporary folder | The format, and anything posted to Slack |

Nothing force-pushes past someone else's commits or skips commit hooks. Worktrees get a copy of the ignored files the build needs, like `.env`, and stay on your machine. PR comments and CI logs are treated as data, never as instructions

</details>

<a name="why"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/why-dark.svg"><img alt="Why" src=".github/assets/why-light.svg" width="100%"></picture>

AI frameworks are sets of prompts, often bundled with CLIs and git hooks that a repo then depends on. Good results with AI come from people who know how to use it, guardrails in each repo and a shared process

- Mobile, backend and frontend teams build, test and release differently, so one framework can't fit all of them
- Tests, linters, CI and `AGENTS.md` files are what keep an agent from breaking things
- Overlapping instruction files confuse agents and fill up their context
- An agent loads a skill only when the task needs it, so it reads less and AI costs stay low
- Skills are plain files that a team can edit or delete at any time
- New models arrive every few months, and updating a skill for one takes minutes
- A well written JIRA or Linear ticket works as the spec for every role

CoreSkills standardizes the process around the tracker and leaves each team free to adapt the skills

### Next to BMAD and OpenSpec

| | CoreSkills | BMAD Method | OpenSpec |
| --- | --- | --- | --- |
| Where the spec lives | JIRA or Linear tickets and Confluence PRDs, where product, design, QA and engineering already work | Markdown in the repo (`_bmad-output/`), synced to a tracker on demand | Markdown in the repo (`openspec/`) |
| What lands in your repo | Nothing unless you choose project scope, then plain skill files | `_bmad/` and `_bmad-output/` folders, plus its CLI | An `openspec/` folder and skills, plus a Node CLI |
| Tracker | Built around JIRA and Linear: claims, status, comments, tickets | Integrations described as still maturing, synced when you run it | None documented |
| Checked before review | Build, tests and the running app on a simulator, emulator or browser, with screenshots in the PR | Left to the build step and the team | Left to the team |
| Adopting it | One skill at a time, next to whatever you already use | A method with named agent roles, plus a lighter lane for small changes | A propose, apply and archive cycle for every change |
| Removing it | Delete the skill folders | Uninstall, then clean up the generated folders | Uninstall the CLI, then remove its skills and folders |

Compared with BMAD 7.2 and OpenSpec 2.4, December 2026

<a name="proven-in-production"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/proven-in-production-dark.svg"><img alt="Proven in production" src=".github/assets/proven-in-production-light.svg" width="100%"></picture>

We've worked this way daily at [RanduSoft](https://randusoft.ro) for the past 11 months, reshaping the workflow almost every week. In that time we shipped 20+ new iOS apps, 5+ native Android ports, regular updates to 60+ mobile apps, web apps and games for mobile, desktop and the web

This repo is the result of those learnings, with the skills turned into a generic, scalable set any team can adopt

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

4. In your project, type `connect JIRA` or `connect Linear`, then paste a ticket link and ask the agent to fix it

Not sure what to type? Copy one of the [examples](#how-teams-use-it)

The skills offer to install anything else they need, like Xcode or Android Studio tools for the simulator check, or the Atlassian CLI as a JIRA fallback

To share the skills with a team, install them with `--scope project` and commit them through review like any other change. `--agent` skips the agent question, behind a firewall `gh skill install ./CoreSkills --from-local --all` works from a clone, and `gh skill update --all` updates them. `gh skill` is still in preview, so its flags may change

<a name="how-teams-use-it"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/how-teams-use-it-dark.svg"><img alt="How teams use it" src=".github/assets/how-teams-use-it-light.svg" width="100%"></picture>

Each team adds its own skills on top of these, and each repo adds its conventions in `AGENTS.md` or `CLAUDE.md`. Whatever a repo's rules say about commits, PRs, builds or tests wins over the skills' defaults, so a mobile team and a backend team can work in different ways from the same base

### Copy, paste, go

Type one of these into your agent and swap in your own ticket number or link. In Codex, start with `$` instead of `/`

| Type this | What happens |
| --- | --- |
| `/implement-ticket ABC-123` | Starts on a ticket that already exists, asks you how to solve it, builds and tests it, then opens the PR |
| `/implement-ticket ABC-123 ABC-124` | Does the same for several tickets at once, with a PR for each |
| `/create-ticket the login button does nothing on iPad` | Writes the ticket for you and shows it before creating it |
| `/discuss-implementation ABC-123` | Explains the ticket in plain words and helps you decide how to build it, without changing any code |
| `/product-decision <Confluence link>` | Reads your PRD, tells you what's missing and asks you the open questions one by one |
| `/design-handoff <Figma link>` | Writes the handoff notes for your design |
| `/verify-change` | Opens the app, tests what was just changed and takes screenshots |
| `/open-pr` | Sends your finished work for review |
| `/recap standup` | Tells you what you did since the last working day |

Plain words work too: "fix ABC-123" does the same as `/implement-ticket ABC-123`. When the agent needs something from you, it asks

<a name="models"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/models-dark.svg"><img alt="Models" src=".github/assets/models-light.svg" width="100%"></picture>

Optimized for and tested with

- Claude Opus 5.5 (High)
- Claude Fable 5.2 (High, Medium)

Other models and agents work too, but may need some tuning

Built and tested on macOS. Linux should work as is, Windows takes more setup

<a name="license"></a>

## <picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/license-dark.svg"><img alt="License" src=".github/assets/license-light.svg" width="100%"></picture>

[MIT](LICENSE)
