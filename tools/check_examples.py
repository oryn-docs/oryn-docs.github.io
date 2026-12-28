"""Checks that the example scripts and all Python in the pages can be read by Python, and that pages show no private folders."""
import ast
import re
import sys
from pathlib import Path

root, bad = Path(__file__).parent.parent, 0
for f in (root / "examples").rglob("*.py"):
    ast.parse(f.read_text(encoding="utf-8"), str(f))
for f in (root / "docs").rglob("*.md"):
    text = f.read_text(encoding="utf-8")
    for block in re.findall(r"```python[^\n]*\n(.*?)```", text, re.S):
        if "--8<--" in block:
            continue
        try:
            ast.parse(block)
        except SyntaxError as e:
            bad += 1
            print(f"{f.name}: {e}")
    if re.search(r"C:\\Users\\(?!you)", text):
        bad += 1
        print(f"{f.name}: a private folder")
sys.exit(bad > 0)
