---
description: Apply a scope or requirement change across all docs
argument-hint: "<description of the change>"
---

Requested change: $ARGUMENTS

Follow `docs/09-RELEASE_AND_OPS.md §6`. Do not write code.
1. Read `AGENTS.md` and all of `docs/`.
2. Add a Q- row in `docs/06-DECISIONS.md` describing the change, options and consequences.
3. List every affected ID and file in this order: 01/02 → 03/04/05 → 07 → 08, and which existing tasks or tests become invalid.
4. Show me the exact proposed edits. After I approve, record the D- decision, apply all edits together, add a spec-sync log row, and run `python scripts/check_docs.py`.
