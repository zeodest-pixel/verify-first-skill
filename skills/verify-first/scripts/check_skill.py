#!/usr/bin/env python3
"""Validate verify-first SKILL.md structure. Exit 1 on failure."""
import pathlib, sys
p = pathlib.Path(__file__).resolve().parent.parent / "SKILL.md"
s = p.read_text(encoding="utf-8")
need = ["name: verify-first", "license: MIT", "no verifier",
        "## Workflow", "## Multi-agent rules", "## Quality bar",
        "## Common errors", "Lex Fridman Podcast #507"]
missing = [n for n in need if n not in s]
if missing:
    print("FAIL missing:", missing); sys.exit(1)
print(f"OK {p} {len(s.splitlines())} lines")
