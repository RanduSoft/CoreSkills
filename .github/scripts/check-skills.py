import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "skills"
README = ROOT / "README.md"
DIAGRAMS = [ROOT / ".github/assets/workflow-dark.svg", ROOT / ".github/assets/workflow-light.svg"]
OFF_DIAGRAM = {"ticket-tracker"}

errors = []

