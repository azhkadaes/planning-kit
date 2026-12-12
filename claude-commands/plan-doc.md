---
description: Fill one planning doc by interviewing you
argument-hint: "<doc file, e.g. docs/02-REQUIREMENTS.md>"
---

Fill in `$ARGUMENTS` by interviewing me. Do not write any code.

1. Read `AGENTS.md`, `$ARGUMENTS`, and every earlier-numbered file in `docs/` that is already filled in.
2. Ask me ONE question at a time, starting with the most important empty section. For each question, give your recommended answer and why, based on what the docs already say.
3. After each answer, write it into `$ARGUMENTS` immediately, using the file's tables and ID formats exactly. Use Glossary terms only.
4. Anything I can't decide yet: add a Q- row to `docs/06-DECISIONS.md` instead of a TBD.
5. When every section is filled or marked N/A, run `python scripts/check_docs.py` and fix what it reports for this file.
6. Finish with: sections filled, Q- rows added, and anything that contradicts another doc.
