import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "skills"
README = ROOT / "README.md"
DIAGRAMS = [ROOT / ".github/assets/workflow-dark.svg", ROOT / ".github/assets/workflow-light.svg"]
OFF_DIAGRAM = {"ticket-tracker", "recap"}

errors = []


def frontmatter_name(path):
    match = re.search(r"^---\n(.*?)\n---", path.read_text(), re.S)
    if not match:
        return None
    found = re.search(r"^name:\s*(\S+)\s*$", match.group(1), re.M)
    return found.group(1) if found else None


skills = sorted(p.name for p in SKILLS.iterdir() if (p / "SKILL.md").is_file())
for name in skills:
    declared = frontmatter_name(SKILLS / name / "SKILL.md")
    if declared != name:
        errors.append(f"skills/{name}/SKILL.md declares name '{declared}', expected '{name}'")

readme = README.read_text()
table = re.search(r"^\| Skill \| Does \|.*?(?=\n\n)", readme, re.M | re.S)
if not table:
    errors.append("README has no skills table starting with '| Skill | Does |'")
table_text = table.group(0) if table else ""
linked = set(re.findall(r"^\| \[`([a-z0-9-]+)`\]\(skills/([a-z0-9-]+)/SKILL\.md\) \|", table_text, re.M))
planned = set(re.findall(r"^\| `([a-z0-9-]+)` \|", table_text, re.M))
for name, folder in linked:
    if name != folder:
        errors.append(f"README links `{name}` to skills/{folder}")
    if folder not in skills:
        errors.append(f"README lists `{name}` but skills/{folder} doesn't exist")
for name in skills:
    if (name, name) not in linked:
        errors.append(f"README skills table is missing `{name}`")

known = set(skills) | planned
diagram_names = []
for diagram in DIAGRAMS:
    texts = set(re.findall(r">([a-z0-9]+(?:-[a-z0-9]+)+|[a-z]+)</text>", diagram.read_text()))
    shown = {t for t in texts if t in known or re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)+", t)}
    diagram_names.append(shown)
    for name in skills:
        if name not in OFF_DIAGRAM and name not in shown:
            errors.append(f"{diagram.name} doesn't show `{name}`")
    for name in shown - known:
        errors.append(f"{diagram.name} shows `{name}`, which is neither a skill nor planned in the README")
    for name in planned - shown:
        errors.append(f"{diagram.name} doesn't show the planned `{name}`")
if diagram_names[0] != diagram_names[1]:
    errors.append("the dark and light workflow diagrams show different skills")

for doc in list(SKILLS.rglob("*.md")) + [README]:
    text = re.sub(r"```.*?```", "", doc.read_text(), flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    for target in re.findall(r"\]\(([^)#\s]+)\)", text):
        if re.match(r"[a-z]+:", target):
            continue
        if not (doc.parent / target).resolve().exists():
            errors.append(f"{doc.relative_to(ROOT)} links to missing {target}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"{len(skills)} skills, README table and workflow diagrams are in sync")
