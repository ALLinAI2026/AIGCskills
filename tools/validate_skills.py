#!/usr/bin/env python3
"""Validate every skill under skills/ against the AIGCskills convention.

Checks (CI-friendly: exits non-zero if any check fails):
  - Each skills/<name>/SKILL.md exists and has YAML frontmatter.
  - Required fields are present and non-empty: name, description, category, summary.
  - Directory name is kebab-case (lowercase, digits, hyphens).
  - The `name` field equals the directory name.
  - `description` is reasonably long (>= 20 chars) so it is actually useful.
"""
import os
import re
import glob
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

REQUIRED = ["name", "description", "category", "summary"]
KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(path):
    """Return (has_fm, {field: value}) for the given SKILL.md."""
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    data = {k: "" for k in REQUIRED}
    if not m:
        return False, data
    fm = m.group(1)
    for key in REQUIRED:
        km = re.search(rf"^{key}:\s*(.+)$", fm, re.M)
        if km:
            data[key] = km.group(1).strip().strip('"').strip("'")
    return True, data


def main():
    skills = sorted(glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md")))
    errors = []
    checked = 0

    if not skills:
        errors.append("No skills found under skills/ — at least one SKILL.md is expected.")

    for sk in skills:
        checked += 1
        dname = os.path.basename(os.path.dirname(sk))
        has_fm, data = parse_frontmatter(sk)

        if not has_fm:
            errors.append(f"[{dname}] SKILL.md is missing YAML frontmatter (a `---` block).")
            continue

        for key in REQUIRED:
            if not data[key]:
                errors.append(f"[{dname}] missing or empty frontmatter field: `{key}`.")

        if data["name"] and data["name"] != dname:
            errors.append(
                f"[{dname}] `name` ({data['name']}) must equal the directory name ({dname})."
            )

        if dname and not KEBAB.match(dname):
            errors.append(
                f"[{dname}] directory name must be kebab-case (lowercase letters, digits, hyphens)."
            )

        if len(data["description"]) < 20:
            errors.append(
                f"[{dname}] `description` is too short (< 20 chars) — make it descriptive."
            )

    print(f"Validated {checked} skill(s).")
    if errors:
        print(f"\n❌ {len(errors)} problem(s) found:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("✅ All skills valid.")
    sys.exit(0)


if __name__ == "__main__":
    main()
