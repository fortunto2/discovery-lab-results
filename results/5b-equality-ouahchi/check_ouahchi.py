"""The five (10,7,4) graphs listed by A. Ouahchi (paper of 1 December 2026, Section 7) are the five of primitives.jsonl."""

import json
import pathlib
import sys

import closure as c

LISTED = """012 034 056 137 258 459 689
012 034 056 078 135 247 689
012 034 056 135 178 279 468
012 034 056 135 278 479 689
012 034 056 137 258 469 789"""
theirs = {c.canon(10, [tuple(map(int, e)) for e in g.split()]) for g in LISTED.splitlines()}
rows = map(json.loads, (pathlib.Path(__file__).parent / "primitives.jsonl").read_text().splitlines())
ours = {c.canon(r["n"], [tuple(e) for e in r["edges"]]) for r in rows if r["n"] == 10}
ok = len(theirs) == 5 and theirs == ours
print("PASS" if ok else "FAIL", "Ouahchi's five graphs equal ours")
sys.exit(not ok)
