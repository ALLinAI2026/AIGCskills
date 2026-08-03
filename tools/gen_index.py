#!/usr/bin/env python3
"""Scan skills/*/SKILL.md and refresh the skill index table in README.md.

The table lives between the markers:
    <!-- SKILLS_START -->
    ...
    <!-- SKILLS_END -->
and is regenerated from each skill's YAML frontmatter
(name / description / category).
"""
import os
import re
import glob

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


def main():
    skills = sorted(glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md")))
    if not skills:
        print("No skills found under skills/")
        return

    rows = ["| Skill | 分类 | 简介 | 路径 |", "|---|---|---|---|"]
    for sk in skills:
        d = parse_frontmatter(sk)
        name = d["name"] or os.path.basename(os.path.dirname(sk))
        rel = os.path.relpath(os.path.dirname(sk), ROOT).replace(os.sep, "/")
        link = f"[{name}]({rel})"
        cat = d["category"] or "—"
        desc = d["summary"] or d["description"] or "—"
        rows.append(f"| {link} | {cat} | {desc} | `{rel}` |")
    block = "\n".join(rows)

    readme = open(README, encoding="utf-8").read()
    new_readme, n = re.subn(
        r"<!-- SKILLS_START -->.*?<!-- SKILLS_END -->",
        f"<!-- SKILLS_START -->\n{block}\n<!-- SKILLS_END -->",
        readme,
        flags=re.S,
    )
    if n == 0:
        print("ERROR: SKILLS_START / SKILLS_END markers not found in README.md")
        return
    open(README, "w", encoding="utf-8").write(new_readme)
    print(f"Updated index with {len(skills)} skill(s).")


if __name__ == "__main__":
    main()
