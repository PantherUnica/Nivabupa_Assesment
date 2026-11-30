# Task Tracker

Last updated: 2026-11-30

States: `todo`, `in progress`, `in review`, `verified`, `blocked`. Owner "Main" is the main agent; "User" is the candidate.

## Overview

| ID | Task | Deliverable | Depends on | Owner | Status | Review |
|----|------|-------------|------------|-------|--------|--------|
| T0 | Project setup | 7 project files | none | Main | verified | `plot.py` run; files checked against protocol and paper |
| T1 | Confirm inputs | Answers to open questions in `assumptions.md` | T0 | User | todo | not reviewed |
| T2 | Q2 email routing | Code, output, policy, tests | T0 | Main + User | in review (awaiting user walkthrough) | Code review PASS; output and word count checked |
| T3 | Q1 estimation | Answer + working; xlsx model; docx notes | T0 | Main + User | in review (awaiting user walkthrough) | Excel recalculated and matched to Python; words counted; docx pages checked |
| T4 | Q3 two statements | 2 answers (`submission/q3_answer.md`); interview notes (`analysis/q3_notes.md`) | T0 | Main + User | in review (awaiting user walkthrough) | Fact-check: no errors, 4 phrases tightened; outside wording review applied; words 119, 118 / 120 |
| T5 | Q4 design | `submission/q4_answer.md` (230/250 words); light wireframe PNG; `analysis/q4_notes.md` | T0 | Main + User | in review (awaiting user walkthrough) | Design review + outside review applied; words counted; both wireframes checked |
| T6 | Q5 AI use | `submission/q5_answer.md` (58/60) | T2–T5 | User + Main | in review (user to confirm wording) | True story confirmed by user: Claude Code + Claude Sonnet 5.5 critic; Q1 disagreement |
| T7 | Assemble submission | `submission/BE22B031_Muskan_Chandani.{docx,pdf,py}` via `analysis/build_submission.py` | T1–T6 | Main | done, awaiting user check | PDF 8 pages read; .py fresh run passes; Q2 output matches |
| T8 | Final review | Checked submission, summary | T7 | Main + User | in progress | T8.1 pass on edited 4-page PDF (counts, Q2 output, math, metadata); 2 optional fixes applied and re-checked |

Order: T2 → T3 → T4 → T5 → T6 → T7 → T8. T2–T5 have no dependencies on each other and may run in parallel. T1 blocks only file naming (T7) and the Q3 choice.

## Subtasks

### T2: Q2 (code + 100 words)
- [x] T2.0 Analyse sample, compare approaches; user chose standard library only, no agentic flow
- [x] T2.1 Fix the input and return interface of `route`
- [x] T2.2 Transcribe the 24-row sample and check it against the PDF (matches a second, independent transcription)
- [x] T2.3 Write two or more tests, including threshold equality and missing confidence
- [x] T2.4 Implement `route` (standard library only): `submission_Q2/q2_route.py` (moved there by the user)
- [x] T2.5 Run at 0.6, 0.7, 0.8, 0.9 and capture the real output: `submission_Q2/q2_answer.md`
- [x] T2.6 Hand-check one threshold against the data (0.8: 14 auto, wrong E09 and E11)
- [x] T2.7 Write the launch policy (99 words, counted by script)
- [x] T2.8 Describe two failing-case tests, one line each
- [x] T2.9 Review: python-reviewer PASS; mutation check shows both tests catch careless versions
- [ ] T2.10 User walkthrough and confirms policy wording; rehearse constraint changes
- [x] T2.11 Review fixes 1, 3, 4, 5: REFUND wording, threshold check moved into `route_by_category`, counters built from the policy, README encoding

### T3: Q1 (150 words + working)
- [x] T3.1 State token assumptions with units
- [x] T3.2 Tokens per day (40.5M)
- [x] T3.3 Monthly cost of A and of B (₹1,62,000 vs ₹1,80,000; utilisation and peak checked)
- [x] T3.4 Recommend one (now B, user's choice after review; was A)
- [x] T3.5 Name the 2× assumption most likely to flip it, and test it numerically (call hours 12 → 24 → B ₹1,80,000, A wins; runner-up GPU headroom)
- [x] T3.5a Outside review applied: flip assumption changed, rental-hours and GPU rows added to the working table
- [x] T3.5b Switched to B on a 12-hour call day: answer, Excel base, Word notes rebuilt; answer 121/150 words
- [x] T3.6 Review: Excel recalculation matches Python on 22 model + 23 sensitivity rows; answer 132/150 words
- [x] T3.7 Excel model `analysis/q1_cost_model.xlsx` and Word notes `analysis/q1_analysis.docx`, built by `analysis/build_q1.py`
- [ ] T3.8 User walkthrough; rehearse constraint changes (docx section 12)

### T4: Q3 (120 words each)
- [x] T4.1 Choose two statements (1 and 4, user's choice)
- [x] T4.2 Draft each: agree or not, mechanism, action or check (116 and 115 words)
- [x] T4.3 Review: independent fact-check (no errors; 4 attackable phrases fixed), word count 116 and 114
- [x] T4.4 Interview notes, including a short view on statements 2, 3 and 5
- [ ] T4.5 User walkthrough

### T5: Q4 (250 words)
- [x] T5.1 Ordered steps marked LLM / code / human (7 steps)
- [x] T5.2 Not automated in v1: asking customers for missing documents (narrowed to one thing after outside review)
- [x] T5.3 Metric: false all-clear rate, weekly blind re-check of 100 green claims, target < 2%
- [x] T5.4 Silent failure: plausible wrong extracted value passes, plus automation bias
- [x] T5.4a Wireframe sketch: `analysis/q4_wireframe.html` → `submission/q4_wireframe.png` (Edge headless)
- [x] T5.5 Review: independent design review (sound; fixed "quote check catches it" logic error, re-upload = quality only, metric over 200 audited); 244/250
- [ ] T5.6 User walkthrough

### T6: Q5 (60 words)
- [ ] T6.1 Draft from the AI-use log in `notes.md`
- [ ] T6.2 User confirms it is true

### T7: Assembly
- [ ] T7.1 Create `submission/`, name files `<roll number>_<name>`
- [ ] T7.2 Build the PDF and check rendering
- [ ] T7.3 Run the final `.py` fresh and match output to the PDF

### T8: Final review
- [ ] T8.1 Limits, completeness, consistency, edge cases
- [ ] T8.2 Interview rehearsal: change one constraint per question
- [ ] T8.3 Update docs and report to user
