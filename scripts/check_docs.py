#!/usr/bin/env python3
"""Check the planning docs for unfilled placeholders and broken ID traceability.

Usage:  python scripts/check_docs.py          (run from the project root)
        python scripts/check_docs.py --quiet  (summary only)
Exit code 0 = clean, 1 = issues found. Standard library only.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
QUIET = "--quiet" in sys.argv

# Where each ID family is defined (first table column / heading in that file).
DEFINED_IN = {
    "R": "02-REQUIREMENTS.md", "AC": "02-REQUIREMENTS.md", "BR": "02-REQUIREMENTS.md",
    "N": "02-REQUIREMENTS.md", "A": "03-ARCHITECTURE.md", "I": "04-DATA_MODEL.md",
    "Q": "06-DECISIONS.md", "D": "06-DECISIONS.md", "T": "08-BUILD_PLAN.md",
}
ID_RE = re.compile(r"\b(AC|BR|R|N|A|I|Q|D|T)-(\d{2,3})\b")
PLACEHOLDER_RE = re.compile(r"\[(?!\s?\]|x\])[^\[\]\n]{1,80}\](?!\()|\{\{[^}]+\}\}")
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)

def strip(text):
    # Drop HTML comments and fenced code so guidance text isn't flagged.
    text = COMMENT_RE.sub(lambda m: "\n" * m.group().count("\n"), text)
    return re.sub(r"```.*?```", lambda m: "\n" * m.group().count("\n"), text, flags=re.S)

files = [ROOT / "AGENTS.md"] + sorted(p for p in DOCS.rglob("*.md") if p.name != "TASK-TEMPLATE.md")
files = [f for f in files if f.exists()]
texts = {f: strip(f.read_text(encoding="utf-8")) for f in files}
issues = 0

def report(title, rows):
    global issues
    if not rows:
        return
    issues += len(rows)
    print(f"\n## {title} ({len(rows)})")
    if not QUIET:
        for r in rows[:200]:
            print("  -", r)

# 1. Placeholders still unfilled
ph = []
for f, t in texts.items():
    for n, line in enumerate(t.splitlines(), 1):
        for m in PLACEHOLDER_RE.finditer(line):
            ph.append(f"{f.relative_to(ROOT)}:{n}  {m.group()}")
report("Unfilled placeholders", ph)

# 2. Definitions: an ID is defined when it starts a table row ("| R-01 |") or a bold AC ("**AC-01**") in its home file.
defined = {}
for fam, home in DEFINED_IN.items():
    p = DOCS / home
    if not p.exists():
        continue
    t = texts.get(p, "")
    pat = re.compile(rf"(?:^\|\s*(?:\[[ x]\]\s*\|\s*)?|\*\*){fam}-(\d{{2,3}})\b", re.M)
    defined[fam] = {f"{fam}-{n}" for n in pat.findall(t)}

# 3. References to IDs that are never defined
undefined = []
for f, t in texts.items():
    for n, line in enumerate(t.splitlines(), 1):
        for fam, num in ID_RE.findall(line):
            i = f"{fam}-{num}"
            if fam in defined and i not in defined[fam]:
                undefined.append(f"{f.relative_to(ROOT)}:{n}  {i} is not defined in {DEFINED_IN[fam]}")
report("References to undefined IDs", sorted(set(undefined)))

# 4. Traceability
def mentioned_in(name, i):
    p = DOCS / name
    return p.exists() and re.search(rf"\b{re.escape(i)}\b", texts.get(p, ""))

trace = []
for i in sorted(defined.get("AC", set()) | defined.get("BR", set()) | defined.get("N", set())
                | defined.get("A", set()) | defined.get("I", set())):
    if not mentioned_in("07-TEST_PLAN.md", i):
        trace.append(f"{i} has no row in 07-TEST_PLAN.md §3")
for i in sorted(defined.get("R", set())):
    if not mentioned_in("08-BUILD_PLAN.md", i):
        trace.append(f"{i} is not covered by any task/traceability row in 08-BUILD_PLAN.md")
report("Traceability gaps", trace)

# 5. Open questions that block work
dec = DOCS / "06-DECISIONS.md"
if dec.exists():
    sec = texts[dec].split("## Decision log")[0]
    openq = [l.strip() for l in sec.splitlines() if re.match(r"^\|\s*Q-\d", l)]
    if openq:
        print(f"\n## Open questions ({len(openq)}) — check what they block")
        if not QUIET:
            for l in openq:
                print("  -", l[:160])

print(f"\n{'CLEAN' if issues == 0 else f'{issues} issue(s) found'} — checked {len(files)} files.")
sys.exit(1 if issues else 0)
