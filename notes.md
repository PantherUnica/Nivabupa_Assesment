# Notes

## Current status (2026-11-30)

- **Phase:** Q2 built and reviewed (`submission/q2_route.py`, `submission/q2_answer.md`); awaiting user walkthrough (T2.10).
- **Next step:** user reads Q2 and confirms the policy wording; then Q1 (T3).
- **Gotcha:** never run `python -` with an empty heredoc here; it opens an interactive session that hangs. Use a script file.
- **Deadline:** about 12 PM; suggested per-question timings ignored. Work goes question by question with the user.
- **Q2 analysis (in-sample, 24 rows):** global 0.6/0.7/0.8/0.9 gives auto 21/18/14/7, wrong 6/4/2/1. CLAIM ≥0.75, POLICY_CHANGE ≥0.70, REFUND manual gives auto 10, wrong 0.
- **Blockers:** none for T2–T5. Roll number and name are needed before T7.
- **Active agents:** none.

## Key context

- Sources: assignment PDF and operating protocol in `Assesment_PDF/`.
- Approach D (dependency-ordered with a review gate per question), proposed in `assumptions.md`.
- Submission: `<roll number>_<name>.pdf` and `.py`.
- Folder is not a git repository.
- Data trap noted in Q2: E23 has no confidence value. E14 sits exactly at 0.80.

## Progress log

| Date | Step | Result |
|------|------|--------|
| 2026-11-30 | Earlier session: reviewed the problem statement | Shared understanding requested |
| 2026-11-30 | Created CLAUDE.md, README.md, ground.md, assumptions.md, tasks.md, notes.md, plot.py (T0) | Done by main agent, no sub-agents (small, coupled work) |
| 2026-11-30 | User decided Q2: standard library only, no agentic or LangChain flow | Recorded in `assumptions.md` |
| 2026-11-30 | Built Q2 code, tests, output and answer (T2.1–T2.9) | In review: awaiting user walkthrough |
| 2026-11-30 | Repo pushed by user to GitHub (`origin/main`, commit 9fbb427) | Review found 5 issues |
| 2026-11-30 | Fixed review items 1, 3, 4, 5; added `.gitignore` with `Assesment_PDF/`; untracked that folder (`git rm --cached`, files kept locally) | Not committed or pushed; PDF still in 9fbb427 on GitHub; repo visibility unchecked |

## Reviews and tests

| Date | Item | Check | Result |
|------|------|-------|--------|
| 2026-11-30 | plot.py | `python -B plot.py` (Python 3.14.6) | Pass: exit 0, T0–T8 listed in dependency order |
| 2026-11-30 | Project files | Self-review against protocol sections 1–2 and the paper (no independent reviewer) | Pass: all required files present |
| 2026-11-30 | q2_route.py | `python -B q2_route.py` (Python 3.14.6) | Pass: all asserts, exit 0; counts 21/6/3, 18/4/6, 14/2/10, 7/1/17; policy 10/0/14 |
| 2026-11-30 | q2_route.py sample | Compared with a separate transcription | Pass: 24 rows identical |
| 2026-11-30 | Q2 tests | Mutations: `>` for `>=`, blank as 0, unguarded `float()` | Pass: all three caught |
| 2026-11-30 | q2_route.py | Independent python-reviewer agent | PASS, no failing input; kept the policy helper because Q2.3 allows a non-single-threshold policy |
| 2026-11-30 | q2_answer.md | Word count by script; pasted output compared with a fresh run | Policy 99/100 words (first draft 105, trimmed); output identical |
| 2026-11-30 | Q2 after review fixes | Tests, mutation check, word count, output match, NaN policy case | Pass: tests and 3 mutants caught; policy 98 words; output identical; NaN policy threshold now raises |

## AI-use log (feeds Q5)

| Date | Tool | Question | What it did | Disagreement or correction (only real ones) |
|------|------|----------|-------------|---------------------------------------------|
| 2026-11-30 | Claude Code | Setup | Read the paper, created project files | none yet |
| 2026-11-30 | Claude Code | Q2 planning | Computed sample metrics; compared deterministic and LangChain routes; advised against LangChain in submitted code (standard-library rule) | none yet |
| 2026-11-30 | Claude Code | Q2 build | Wrote code, tests and answer draft; ran review | none yet (user to add any real correction) |
