# GUIDE — how to drive an AI agent through this kit

A step-by-step playbook for you (the human). Each step says what to do, which command to run, and what "done" looks like.
Commands are Claude Code slash commands (`.claude/commands/`); for other tools paste the same prompt from `PROMPTS.md`.

## Step 0 · Set up (10 min, once per project)
1. Copy this whole folder into the project root (so `AGENTS.md`, `CLAUDE.md`, `docs/`, `scripts/`, `.claude/` sit at the top level).
2. Delete docs that don't apply (e.g. `05-UI_SPEC.md` for a backend-only project) and remove their row from the table in `AGENTS.md`.
3. Commit: `git add -A && git commit -m "Add planning kit"`.
4. Tool setup (Claude Code: move `claude-commands/*.md` into `.claude/commands/` first):
   - **Claude Code:** nothing else; it reads `CLAUDE.md` (which imports `AGENTS.md`) and the slash commands.
   - **Cursor:** create `.cursor/rules/project.mdc` with "Always follow AGENTS.md" and set it to always apply.
   - **Codex / others:** they read `AGENTS.md` automatically or paste it as the first message.

## Step 1 · Plan (before any code)
Run each command in a session, answer the questions, review the file it writes.

| Order | Command | Done when |
|---|---|---|
| 1 | `/plan-doc docs/01-PRODUCT.md` | Problem, outcome, success measure, MVP scope and **non-goals** written |
| 2 | `/plan-doc docs/02-REQUIREMENTS.md` | Every Must R- has AC including a failure/boundary case; glossary complete |
| 3 | `/plan-doc docs/03-ARCHITECTURE.md` | Stack with reasons, layers, A- rules, "Where does X go?" map, routes, trust boundaries |
| 4 | `/plan-doc docs/04-DATA_MODEL.md` | Entities, states, invariants, public/private fields, enums |
| 5 | `/plan-doc docs/05-UI_SPEC.md` | Tokens source, component rules, required states (UI only) |
| 6 | `/plan-doc docs/07-TEST_PLAN.md` then `/plan-tests` | Tools + commands filled; every AC/BR/I/N/A has a planned test |
| 7 | `/plan-tasks` | Phases + tasks with Covers, Depends on, Evidence; T-00 and T-01 first |
| 8 | Fill `AGENTS.md` Commands, Off-limits, Conventions yourself | No `[..]` left in AGENTS.md |
| 9 | `/audit-docs` → approve fixes | No contradictions or gaps reported |
| 10 | `/ready-check` | Verdict **READY** |

Tips: answer "N/A" rather than skip; anything you can't decide becomes a Q- row, not a TBD. Run `python scripts/check_docs.py` any time.

## Step 2 · Build (repeat per task)
| Step | You do | Command |
|---|---|---|
| 1 | Write the task brief and read it | `/brief T-XX` |
| 2 | New session, start the task | `/start-task T-XX` |
| 3 | If Approval is "plan first": check the plan names the right files and tests, then reply "go" | — |
| 4 | If checks fail | `/fix-checks` |
| 5 | **New session**, review the work | `/review-task T-XX` |
| 6 | If CHANGES NEEDED: paste the list back into the task session | — |
| 7 | Merge; tick the task in `08-BUILD_PLAN.md` | — |
| 8 | If the agent made a mistake worth preventing | `/add-lesson "<what happened>"` |

Coming back after a break: `/resume`.
Start T-00 (test harness + CI) and T-01 (architecture smoke test) before any feature task.

## Step 3 · Change (whenever scope changes)
Never just tell the agent "also add X" mid-task. Run `/change "<what changed>"`, approve the edits, then re-brief affected tasks.

## Step 4 · Release
1. `/release-check B00X` → fix blockers until **GO**.
2. Deploy yourself, following `09-RELEASE_AND_OPS.md §3`, then run the post-deploy smoke test.
3. After any incident: add a regression test and run `/add-lesson`.

## Habits that keep the agent consistent
- One task per session; fresh session for reviews.
- Keep `AGENTS.md` short; move detail into `docs/`.
- Update docs in the same change as the code; stale docs are worse than none.
- When the agent asks a question, answer it in the doc (Q- → D-), not only in chat, so the next session knows.
- Prefer adding an automated check over adding another rule line.
