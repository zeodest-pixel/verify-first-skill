#!/usr/bin/env python3
"""Validate SKILL.md frontmatter and required sections."""
import pathlib, re, sys
p = pathlib.Path(__file__).resolve().parent.parent / "SKILL.md"
t = p.read_text(encoding="utf-8")
errors = []
m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
if not m: errors.append("missing frontmatter")
else:
    fm = m.group(1)
    for k in ("name:", "description:"):
        if k not in fm: errors.append(f"frontmatter missing {k}")
    if "name: verify-first" not in fm: errors.append("name != verify-first")
for s in ("## Workflow", "## Quality bar", "## Common errors"):
    if s not in t: errors.append(f"missing section {s}")
if len(t.splitlines()) < 40: errors.append("skill too thin (<40 lines)")
print("FAIL: " + "; ".join(errors) if errors else f"OK {p} ({len(t.splitlines())} lines)")
sys.exit(1 if errors else 0)
