# CoreSkills

Agent Skills for JIRA and Linear ticket work, one folder per skill under `skills/`, each with a `SKILL.md` whose `name` matches the folder

Workflow: trunk

## When a skill is added, renamed or removed

Update all of these in the same change:

- The skills table in `README.md`: a linked row for each skill, an unlinked row for each planned one
- Both workflow diagrams, `.github/assets/workflow-dark.svg` and `.github/assets/workflow-light.svg`, for every skill in the flow. `ticket-tracker` stays out of the diagram since every skill uses it, and `recap` since it sits outside the flow
- Every reference to the skill in other skills and in the README

Then run the check, which CI also runs on every push:

```bash
python3 .github/scripts/check-skills.py
```

## Artwork

README images live in `.github/assets` as SVG, each with a `-dark` and a `-light` variant shown through `<picture>`. Change both variants together, use system font stacks only, and keep text legible at about 840px wide

## Writing

Skills, docs, commits and PR text stay short and plain: no em dashes, no periods at the end of sentences, no "X, not Y" contrasts, slogans or filler
