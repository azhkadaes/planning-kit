---
description: Check all planning docs for gaps, contradictions and broken traceability
---

Audit the planning docs. Do not write code and do not change any doc yet.

1. Run `python scripts/check_docs.py` and include its output.
2. Read `AGENTS.md` and every file in `docs/`.
3. Report, as a numbered list with file + ID for each item:
   - contradictions between docs (scope, names, rules, routes, fields, states)
   - terms used that are not in the Glossary, or synonyms of Glossary terms
   - Must requirements or AC without a planned test in 07 §3 or a task in 08
   - A- rules or invariants without an enforcement mechanism or test
   - vague requirements (no measurable target, no failure case)
   - anything an agent would have to guess
4. For each item, propose the exact fix. Wait for my approval before editing.
