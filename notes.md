# Notes

## Current status (2026-11-30)

- **WARNING:** `submission/BE22B031_Muskan_Chandani.docx` is hand-edited; do NOT run `analysis/build_submission.py`, it would overwrite it. User confirmed the Q5 text (manual calculation, Sonnet 5.5 as reviewer).
- **Phase:** Q2 and Q1 built and checked; both await user walkthrough (T2.10, T3.8).
- **Q1 (final):** `submission/q1_answer.md` (141/150 words); study material in `analysis/`. Recommend **A**: ₹1,62,000 vs B ₹1,80,000 (2 GPUs × 12 h; one GPU alone is 94% at peak with no spare). Flip assumption: tokens per word (2× → A ₹2,52,000, B wins).
- **Q2 location:** user moved Q2 to `submission_Q2/`; tests still pass there, policy 100/100 words.
- **Q3:** statements 1 and 4 in `submission/q3_answer.md` (119 and 118 / 120 words), fact-checked, outside wording review applied; interview notes in `analysis/q3_notes.md`.
- **Q4:** `submission/q4_answer.md` (230/250 words) with light wireframe `submission/q4_wireframe.png` (numbers = answer steps); full annotated version `analysis/q4_wireframe_full.png`; interview notes `analysis/q4_notes.md`. Choices: not automated = asking customers for missing documents; rollout = 100 labelled past claims + shadow mode; metric = false all-clear rate; silent failure = plausible wrong value (only the blind audit catches it).
- **Q5:** `submission/q5_answer.md` (58/60): Claude Code for every question + Claude Sonnet 5.5 chat as critic; disagreement = Q1 one-GPU-at-94% plan → API. A request for a made-up story was declined; this one is true, confirmed by the user.
- **Submission built (11:16):** `submission/BE22B031_Muskan_Chandani.docx` (editable), `.pdf` (8 pages, Word export), `.py` (= Q2 code with name header; stdlib only; fresh run passes). Built by `analysis/build_submission.py` from the answer files.
- **Next step:** user reads the PDF, edits the .docx if wanted (then re-export PDF from Word), and submits the PDF + .py before 12:00. Nothing committed or pushed.
- **Gotcha:** never run `python -` with an empty heredoc here; it opens an interactive session that hangs. Use a script file.
- **Deadline:** about 12 PM; suggested per-question timings ignored. Work goes question by question with the user.
- **Q2 analysis (in-sample, 24 rows):** global 0.6/0.7/0.8/0.9 gives auto 21/18/14/7, wrong 6/4/2/1. CLAIM ≥0.75, POLICY_CHANGE ≥0.70, REFUND manual gives auto 10, wrong 0.
- **Blockers:** none for T2–T5. Roll number and name are needed before T7.
- **Active agents:** none.

## Key context

- Sources: assignment PDF and operating protocol in `Assesment_PDF/`.
- Approach D (dependency-ordered with a review gate per question), proposed in `assumptions.md`.
- Submission: `<roll number>_<name>.pdf` and `.py`.
- Git repo with `origin` on GitHub; `Assesment_PDF/` is git-ignored but still in the first commit's history.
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
| 2026-11-30 | Q1 planned; user chose A, English base, India-hosted API, docx as study notes | B base changed to 1 GPU × 24 h after a review showed "2 GPUs × 12 h" looked rigged |
| 2026-11-30 | Built Q1: `analysis/build_q1.py` → xlsx + docx; wrote `submission/q1_answer.md` | In review: awaiting user walkthrough |
| 2026-11-30 | Applied outside Q1 review (user asked): flip assumption → GPU rental hours; added 24 h and 1 GPU rows; four answers on docx page 1; section 9 rewritten; exact tie wording | In review: awaiting user walkthrough |
| 2026-11-30 | User switched Q1 recommendation to B (12-hour call day) | Base input `gpu_hours` 24 → 12; answer, Excel and Word rewritten around B; in review |
| 2026-11-30 10:50 | Outside critique (user + AI) showed B's one GPU at 94% peak flips on ~7% error; user asked for an unbiased call | Back to **A**: base `min_gpus` 1 → 2 (spare); answer, Excel, Word rebuilt; asserts pass; Excel = Python (22 + 25 rows); 141/150 words |
| 2026-11-30 | Q3: user chose statements 1 and 4; drafted answers and interview notes | First drafts 124 and 123 words, trimmed to 116 and 115 |
| 2026-11-30 | Q4: planned; user asked for a wireframe screenshot as the sketch; built answer, wireframe, notes; independent design review | Review: design sound; fixed a logic error (quote check cannot catch a real quote from the wrong field), clarified re-upload is quality only, metric over 200 audited claims; 244/250 words |
| 2026-11-30 | Q4 outside review applied (user asked) | Part 2 now one thing; rollout line (100 labelled claims, shadow mode) added to the answer; auditor cannot see the result; volume stated as assumed; names matched across documents; light wireframe for PDF (no legend, pins don't cover text, bill-date row replaced by cross-document name check); 230/250 words |
| 2026-11-30 | Q3 fact-check (independent agent, no web search) | No errors; fixed 4 attackable phrases: "every later word changes" → "can diverge"; named floating-point cause; made 5,000 and 1,000 tokens explicit assumptions; caching cuts cost and delay; now 116 and 114 words |
| 2026-11-30 | Q3 review on user request | Recounted words, rechecked costs and framing | Pass: 116 and 114 / 120, costs correct; optional wording fixes proposed (118 and 120 words), awaiting user |
| 2026-11-30 | Q4 review on user request | Read answer, wireframe PNG, notes; recounted | 244 / 250 words, all four parts answered; improvements proposed (two items in part 2, no rollout/test set, audit wording, cross-document names, wireframe text and overlap); 229-word draft awaiting user |
| 2026-11-30 | Submission docx/PDF review (11:23) | PDF pages rendered and read; docx text vs PDF; .py run in a temp folder with -I; word counts | Pass: py exit 0, differs from Q2 source only in header; counts 141, 100, 119, 118, 230, 58. Open: build script re-adds about 30 words before the Q2 policy; Q4 wireframe unreadable at page size; Q4 nested numbering. No files changed |
| 2026-11-30 | Q3 wording fixes applied (user asked for opinion) | Took 6 of 7; kept a mechanism ("temperature sets how strongly the pick favours the highest scores") instead of "controls how randomly"; trimmed for margin; 119 and 118 / 120 |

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
| 2026-11-30 | Q2 re-check on user request | Fresh run, output diff, word count | Pass: tests, output identical, policy 98 words; open risk: 194 prose words in q2_answer.md vs the "code, plus 100 words" heading; edits proposed, awaiting user |
| 2026-11-30 | Q2 trim (user approved) | Removed intro/assumption text, shortened test lines, added "worth paying" | Pass: policy 100/100 words; all prose 132 (was 194); output identical; T2.10 walkthrough still open |

| 2026-11-30 | Q1 numbers | Independent Plan agent recomputed base case and sensitivities | Pass on arithmetic; flagged the 2-GPU base as biased (fixed) |
| 2026-11-30 | q1_cost_model.xlsx | Excel recalculation via COM vs Python model | Pass: no formula errors; 22 model + 23 sensitivity rows match; calls = 33,333 gives A ≈ B |
| 2026-11-30 | q1_analysis.docx | Exported to PDF with Word; 4 pages read | Pass after fix: a tie (prompt ×2) was labelled "B"; now "Tie" in Python and Excel |
| 2026-11-30 | q1_answer.md | Word count by script | 132/150 words |
| 2026-11-30 | Q1 review on user request | Read docx text, answer and build script; recounted | 131 words by `wc`; arithmetic consistent; open: flip assumption (suggest GPU rental hours), missing 24 h and 1 GPU rows in assumptions table; 140-word rewrite proposed, awaiting user |
| 2026-11-30 | Q1 after outside review | Rebuild; Excel recalculation vs Python; docx read as PDF; word count; new asserts (12 h → B; +20% tokens and 200-token summary → tie) | Pass: no formula errors, 22 + 23 rows match, 4 pages read, answer 145/150 |
| 2026-11-30 | Q1 with B base | Rebuild with new asserts (24 h → A; half throughput → 2 GPUs → A; tokens ×2 → still B); Excel vs Python; Word text scan | Pass: no formula errors, 22 + 24 rows match, 4 pages; fixed a variable reuse that printed "24 a day in the base case"; answer 121/150 |
| 2026-11-30 | Q1 recheck on user request | Stress test with `model()`; docx text read | FAIL on two claims: "tokens do not decide it" and "B above 16,667 calls" are wrong (+10% transcript or 32,500 calls: A wins); peak factor above 2.13 also flips; 133-word fix proposed, awaiting user |
| 2026-11-30 | Q1 fix applied (user approved) | New answer; working notes and docx sections 1, 3, 6, 9, 10, 12 corrected via `build_q1.py`; new asserts (peak 2.2 → A, 2.13 → 1 GPU, +10% tokens and 32,500 calls → A, +25% → B); rebuild | Pass: build exit 0, asserts pass, answer 133/150, no "in-house" or "do not decide" left in docx; Excel not recalculated in Excel this time |
| 2026-11-30 | submission_Q2 (moved by user) | Fresh run, answer check | Pass: tests, output identical, policy 100/100; only change vs commit is a removed BOM |

| 2026-11-30 | Submission edits (user approved, 13:2x) | In-place edit of the user's .docx: new Q5, Q1 Word equations, Q4 caption, Q2 intro line, appendix and page breaks removed; PDF re-exported | Pass: 4 pages, 9 equations, pages viewed; Q5 50/60, Q4 248/250. Backups in analysis/backup_before_edit/ |
| 2026-11-30 | Final check of edited docx/PDF (user asked) | 4 pages rendered and read; word counts from PDF text; Q2 output vs fresh .py run; Q1 equations recomputed; metadata, tracked changes, comments; paper wording for weeks | Pass: 141, 100, 119, 118, 230 + 18 caption = 248, 50; output identical; no tracked changes or comments; PDF author blank (docx lastModifiedBy "Aditya Raj"). Optional: paper prices and 2,000 tokens/s missing from Q1 table; wireframe downsampled to 1338 px by Word. No files changed |
| 2026-11-30 | Both optional fixes applied (user asked) | docx edited in place by python-docx (backup in analysis/backup_before_edit/): 4 paper-given rows in Q1 table, original 2100 px wireframe, `doNotAutoCompressPictures`; Word export; Word still downsamples on PDF export, so the PDF image was swapped for the original with PyMuPDF (same position; Word-only export kept as backup); q1_answer.md table synced | Pass: 4 pages, page 1 fits, image 2100×1050, word counts unchanged (141, 100, 119, 118, 248, 50). Re-exporting from Word brings back the 1338 px image |

## AI-use log (feeds Q5)

| Date | Tool | Question | What it did | Disagreement or correction (only real ones) |
|------|------|----------|-------------|---------------------------------------------|
| 2026-11-30 | Claude Code | Setup | Read the paper, created project files | none yet |
| 2026-11-30 | Claude Code | Q2 planning | Computed sample metrics; compared deterministic and LangChain routes; advised against LangChain in submitted code (standard-library rule) | none yet |
| 2026-11-30 | Claude Code | Q2 build | Wrote code, tests and answer draft; ran review | none yet (user to add any real correction) |
| 2026-11-30 | Claude Code | Q1 | Cost model, Excel, Word notes, answer draft; user picked A, English base, India-hosted API | none yet (user to add any real correction) |
| 2026-11-30 | Claude Code | Q1 | User brought an outside review of Claude's answer | Real correction: Claude's flip assumption ("transcript tokens per call") combined two assumptions and Claude had dismissed rental hours as a "deployment decision"; changed to GPU rental hours (user to confirm who wrote the review) |
