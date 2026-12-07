#!/usr/bin/env python3
"""Quality gate for the skills in this repo. Standard library only, no network.

Per skill (skills/<name>/SKILL.md):
 1. frontmatter has name, description, license, version, last_verified, depends_on
 2. description says when to use ("Use when") and when not ("Do NOT use for")
 3. SKILL.md stays under MAX_SKILL_LINES lines
 4. every references/*.md is linked from SKILL.md
 5. every local markdown link resolves
 6. reference files over TOC_MIN_LINES lines have a "## Contents" list
 7. depends_on points at skills that exist, and the skill card README.md has all required sections
 7b. the wrong-defaults section is the first section after Workflow, in every skill
Repo-wide:
 8. no long paragraph is repeated in two different skills
 9. every file with a month-year claim is registered in CLAIMS.md

Usage: python3 scripts/check_skills.py [--strict-duplicates] [--json]
Exit code 1 when any error is found.
"""
import json
import re
import sys
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
REQUIRED = ["name", "description", "license", "version", "last_verified", "depends_on"]
MAX_SKILL_LINES = 500
WRONG_DEFAULTS = "Wrong defaults, and when they are right"
TOC_MIN_LINES = 200
PARAGRAPH_MIN_WORDS = 25
CARD_SECTIONS = [
    "## When to use",
    "## When not to use",
    "## Inputs you need",
    "## Outputs to expect",
    "## Files in this skill",
    "## Limits",
    "## Right and wrong",
    "## Verification",
]
MONTH_YEAR = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)"
    r"\s+(20\d\d)\b"
)

errors, warnings = [], []


def fail(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def read_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        fail(f"{path}: no YAML frontmatter block")
        return {}, text
    data, key = {}, None
    for line in m.group(1).split("\n"):
        if not line.strip():
            continue
        if line[0] not in " \t" and ":" in line:
            key, _, value = line.partition(":")
            key, value = key.strip(), value.strip()
            if value in (">-", ">", "|", "|-"):
                data[key] = ""
            else:
                data[key] = value
        elif key:
            data[key] = (data.get(key, "") + " " + line.strip()).strip()
    return data, text[m.end():]


def paragraphs(text):
    out = []
    for block in re.split(r"\n\s*\n", text):
        block = " ".join(block.split())
        if block.startswith(("#", "|", "```", "-", "*", ">")) or len(block.split()) < PARAGRAPH_MIN_WORDS:
            continue
        out.append(re.sub(r"[^a-z0-9 ]", "", block.lower()))
    return out


seen_paragraphs = {}
dated_files = {}

skills = sorted(p for p in SKILLS.iterdir() if p.is_dir())
if len(skills) != 11:
    warn(f"expected 11 skills, found {len(skills)}")
names = {p.name for p in skills}

for skill in skills:
    skill_md = skill / "SKILL.md"
    if not skill_md.exists():
        fail(f"{skill.name}: SKILL.md missing")
        continue
    fm, body = read_frontmatter(skill_md)
    for key in REQUIRED:
        if key not in fm:
            fail(f"{skill.name}: frontmatter missing '{key}'")
    if fm.get("name") != skill.name:
        fail(f"{skill.name}: frontmatter name '{fm.get('name')}' does not match folder")
    desc = fm.get("description", "")
    if "Use when" not in desc:
        fail(f"{skill.name}: description has no 'Use when' clause")
    if "Do NOT use for" not in desc:
        fail(f"{skill.name}: description has no 'Do NOT use for' clause")
    if fm.get("license") != "MIT":
        fail(f"{skill.name}: license is not MIT")
    if not re.fullmatch(r"\d+\.\d+\.\d+", fm.get("version", "")):
        fail(f"{skill.name}: version is not semver")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fm.get("last_verified", "")):
        fail(f"{skill.name}: last_verified is not YYYY-MM-DD")
    deps = [d.strip() for d in fm.get("depends_on", "[]").strip("[]").split(",") if d.strip()]
    for dep in deps:
        if dep not in names:
            fail(f"{skill.name}: depends_on '{dep}' is not a skill in this repo")
        if dep == skill.name:
            fail(f"{skill.name}: depends_on itself")

    lines = body.count("\n") + 1
    if lines > MAX_SKILL_LINES:
        fail(f"{skill.name}: SKILL.md is {lines} lines, over the {MAX_SKILL_LINES} cap")

    card = skill / "README.md"
    if not card.exists():
        fail(f"{skill.name}: README.md skill card missing")
    else:
        card_text = card.read_text(encoding="utf-8")
        for heading in CARD_SECTIONS:
            if heading not in card_text:
                fail(f"{skill.name}: skill card has no '{heading}' section")

    refs = sorted((skill / "references").glob("*.md")) if (skill / "references").is_dir() else []
    for ref in refs:
        if ref.name not in body:
            fail(f"{skill.name}: references/{ref.name} is never linked from SKILL.md")
        ref_text = ref.read_text(encoding="utf-8")
        if ref_text.count("\n") > TOC_MIN_LINES and "## Contents" not in ref_text:
            fail(f"{skill.name}: references/{ref.name} is {ref_text.count(chr(10))} lines with no '## Contents'")
        if MONTH_YEAR.search(ref_text):
            dated_files.setdefault(f"skills/{skill.name}/references/{ref.name}", []).append(ref.name)

    headings = re.findall(r"(?m)^## (.+)$", body)
    if "Workflow" not in headings:
        fail(f"{skill.name}: SKILL.md has no '## Workflow' section")
    else:
        i = headings.index("Workflow")
        after = headings[i + 1] if i + 1 < len(headings) else "nothing"
        if after != WRONG_DEFAULTS:
            fail(f"{skill.name}: first section after Workflow is '{after}', not the wrong-defaults table")

    for md in [skill_md, *refs]:
        for link in re.findall(r"\]\(([^)#\s]+)\)", md.read_text(encoding="utf-8")):
            if link.startswith(("http://", "https://", "mailto:")):
                continue
            if not (md.parent / link).resolve().exists():
                fail(f"{md.relative_to(ROOT)}: broken link {link}")

    for para in paragraphs(body + "\n\n".join(r.read_text(encoding="utf-8") for r in refs)):
        owner = seen_paragraphs.get(para)
        if owner and owner != skill.name:
            warn(f"duplicate paragraph in {owner} and {skill.name}: {para[:70]}...")
        seen_paragraphs.setdefault(para, skill.name)

claims_path = ROOT / "CLAIMS.md"
claims_text = claims_path.read_text(encoding="utf-8") if claims_path.exists() else ""
for path in dated_files:
    if path not in claims_text:
        fail(f"{path} contains a month-year claim but is not registered in CLAIMS.md")

strict_dupes = "--strict-duplicates" in sys.argv
if strict_dupes:
    errors.extend(w for w in warnings if w.startswith("duplicate paragraph"))
    warnings = [w for w in warnings if not w.startswith("duplicate paragraph")]

for msg in errors:
    print("ERROR " + msg)
for msg in warnings:
    print("WARN  " + msg)
print(f"\n{len(skills)} skills checked, {len(errors)} errors, {len(warnings)} warnings")
if "--json" in sys.argv:
    print(json.dumps({"skills": len(skills), "errors": errors, "warnings": warnings}, indent=2))
sys.exit(1 if errors else 0)
