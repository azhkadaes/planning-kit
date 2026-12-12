---
description: Run the ready-to-code gate before the first task
---

Check whether this project is ready for coding. Do not write code.

1. Run `python scripts/check_docs.py`.
2. Go through every item of the "Ready-to-code gate" in `README.md`. For each, answer PASS or FAIL with the file/ID that proves it.
3. List blocking Q- rows from `docs/06-DECISIONS.md` and the tasks they block.
4. Verdict: READY or NOT READY, followed by the shortest list of fixes needed.
