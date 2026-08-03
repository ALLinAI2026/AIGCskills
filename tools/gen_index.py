#!/usr/bin/env python3
"""Scan skills/*/SKILL.md and refresh the skill index table in README.md.

The table lives between the markers:
    <!-- SKILLS_START -->
    ...
    <!-- SKILLS_END -->
and is regenerated from each skill's YAML frontmatter
(name / summary / category).

Usage:
    python tools/gen_index.py          # write the refreshed table into README.md
    python tools/gen_index.py --check  # dry-run: exit 1 if README index is stale (CI)
"""
import os
import re
import glob
import sys
import argparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")


def parse_frontmatter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    data = {"name": "", "description": "", "category": "", "summary": ""}
    if not m:
        return data
    fm = m.group(1)
    for key in data:
        km = re.search(rf"^{key}:\s*(.+)$", fm, re.M)
        if km:
            data[key] = km.group(1).strip().strip('"').strip("'")
    return data


def build_block():
    """Return (markdown_table, skill_count) or (None, 0) when no skills exist."""
    skills = sorted(glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md")))
    if not skills:
        return None, 0
    rows = ["| Skill | 分类 | 简介 | 路径 |", "|---|---|---|---|"]
    for sk in skills:
        d = parse_frontmatter(sk)
        name = d["name"] or os.path.basename(os.path.dirname(sk))
        rel = os.path.relpath(os.path.dirname(sk), ROOT).replace(os.sep, "/")
        link = f"[{name}]({rel})"
        cat = d["category"] or "—"
        desc = d["summary"] or d["description"] or "—"
        rows.append(f"| {link} | {cat} | {desc} | `{rel}` |")
    return "\n".join(rows), len(skills)


def render(readme, block):
    """Replace the SKILLS markers in `readme` with `block`. Returns (new, replaces)."""
    return re.subn(
        r"<!-- SKILLS_START -->.*?<!-- SKILLS_END -->",
        f"<!-- SKILLS_START -->\n{block}\n<!-- SKILLS_END -->",
        readme,
        flags=re.S,
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--check",
        action="store_true",
        help="dry-run: exit 1 if the README index is out of date",
    )
    args = ap.parse_args()

    block, count = build_block()
    if block is None:
        print("No skills found under skills/")
        sys.exit(0)

    readme = open(README, encoding="utf-8").read()
    new_readme, n = render(readme, block)
    if n == 0:
        print("ERROR: SKILLS_START / SKILLS_END markers not found in README.md")
        sys.exit(1)

    if args.check:
        if new_readme == readme:
            print(f"✅ Index up to date ({count} skill(s)).")
            sys.exit(0)
        print(f"❌ Index is out of date ({count} skill(s)). Run: python tools/gen_index.py")
        sys.exit(1)

    open(README, "w", encoding="utf-8").write(new_readme)
    print(f"Updated index with {count} skill(s).")


if __name__ == "__main__":
    main()
