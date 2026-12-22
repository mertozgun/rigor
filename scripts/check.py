#!/usr/bin/env python3
"""Consistency checks for rigor. Run from anywhere: python3 scripts/check.py"""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
skills = root / "skills"
skill_names = {p.parent.name for p in skills.glob("*/SKILL.md")}
problems = []


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return dict(re.findall(r"^([a-z-]+): *(.*)$", m.group(1), re.M)) if m else {}


for name in sorted(skill_names):
    fm = frontmatter((skills / name / "SKILL.md").read_text())
    if fm.get("name") != name:
        problems.append(f"skills/{name}/SKILL.md: name is {fm.get('name')!r}, expected {name!r}")
    if not 0 < len(fm.get("description", "")) <= 1024:
        problems.append(f"skills/{name}/SKILL.md: description missing or over 1024 chars")
    policy = skills / name / "agents" / "openai.yaml"
    codex_hidden = policy.exists() and "allow_implicit_invocation: false" in policy.read_text()
    if (fm.get("disable-model-invocation") == "true") != codex_hidden:
        problems.append(f"skills/{name}: hidden in one host only; "
                        "set disable-model-invocation and agents/openai.yaml together")

for path in [root / "README.md", *skills.rglob("*.md")]:
    rel = path.relative_to(root)
    text = path.read_text()
    for m in re.finditer(r"the `([a-z0-9-]+)` skill", text):
        if m.group(1) not in skill_names:
            problems.append(f"{rel}: unknown skill {m.group(1)}")
    for m in re.finditer(r"playbooks/[a-z0-9-]+\.md", text):
        if not (skills / "rigor" / m.group(0)).exists():
            problems.append(f"{rel}: unknown playbook {m.group(0)}")
    for m in re.finditer(r"\]\(([^)#:\s]+)\)", text):
        if not (path.parent / m.group(1)).exists():
            problems.append(f"{rel}: broken link {m.group(1)}")
    for placeholder, base in (("<this skill's dir>/", path.parent), ("<rigor skill dir>/", skills / "rigor")):
        for m in re.finditer(re.escape(placeholder) + r"([\w./-]+)", text):
            if not (base / m.group(1)).resolve().exists():
                problems.append(f"{rel}: path {placeholder}{m.group(1)} doesn't exist")

# rigor's SKILL.md is in context on every rigor turn, so growth here costs the most.
size = len((skills / "rigor" / "SKILL.md").read_text())
if size > 5000:
    problems.append(f"skills/rigor/SKILL.md is {size} chars; keep it under 5000 by removing something")

readme_skills = set(re.findall(r"^\| `([a-z0-9-]+)` \|", (root / "README.md").read_text(), re.M))
if readme_skills != skill_names:
    problems.append(f"README skills table: missing {sorted(skill_names - readme_skills)}, extra {sorted(readme_skills - skill_names)}")

print("\n".join(problems) or f"ok: {len(skill_names)} skills")
sys.exit(1 if problems else 0)
