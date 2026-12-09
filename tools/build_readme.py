"""Rebuild README.md from the header docstring of every file in lc/.

Run from the repo root:  python tools/build_readme.py
"""
import ast
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rows = []
for path in sorted((ROOT / "lc").glob("*.py")):
    doc = ast.get_docstring(ast.parse(path.read_text())) or ""
    lines = doc.splitlines()
    m = re.match(r"LC (\d+)\. (.+)", lines[0]) if lines else None
    if not m:
        continue
    num, title = m.groups()
    meta = " ".join(lines[1:])
    get = lambda key: (re.search(key + r":\s*([^|\n]+?)\s*(\||Day|$)", meta) or [None, ""])[1]
    day = re.search(r"Day (\d+) \((\d{4}-\d{2}-\d{2})", meta)
    rows.append((int(num), title, get("Difficulty"), get("Pattern"),
                 day.group(1) if day else "", day.group(2) if day else "", path.name))

rows.sort()
easy = sum(r[2] == "Easy" for r in rows)
med = sum(r[2] == "Medium" for r in rows)
hard = sum(r[2] == "Hard" for r in rows)
out = [
    "# LeetCode solutions",
    "",
    "My Python solutions from a 6-month interview-prep plan. Each file starts with the approach,",
    "time/space complexity and what I learned, then my accepted code exactly as I submitted it,",
    "and an improved version or review notes where there is one.",
    "",
    f"**Solved: {len(rows)}** (Easy {easy} · Medium {med} · Hard {hard})",
    "",
    "| # | Problem | Difficulty | Pattern | Day | Date |",
    "|---|---|---|---|---|---|",
]
for num, title, diff, pat, day, date, name in rows:
    out.append(f"| {num} | [{title}](lc/{name}) | {diff} | {pat} | {day} | {date} |")
(ROOT / "README.md").write_text("\n".join(out) + "\n")
print(f"README.md: {len(rows)} problems")
