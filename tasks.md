# Task Tracker

Last updated: 2026-11-30

States: `todo`, `in progress`, `in review`, `verified`, `blocked`. Owner "Main" is the main agent; "User" is the candidate.

## Overview

| ID | Task | Deliverable | Depends on | Owner | Status | Review |
|----|------|-------------|------------|-------|--------|--------|
| T0 | Project setup | 7 project files | none | Main | verified | `plot.py` run; files checked against protocol and paper |
| T1 | Confirm inputs | Answers to open questions in `assumptions.md` | T0 | User | todo | not reviewed |
| T2 | Q2 email routing | Code, output, policy, tests | T0 | Main + User | in review (awaiting user walkthrough) | Code review PASS; output and word count checked |
| T3 | Q1 estimation | Answer + working | T0 | Main | todo | not reviewed |
| T4 | Q3 two statements | 2 answers | T0 (choice from T1 or recommendation) | Main | todo | not reviewed |
| T5 | Q4 design | Answer, optional sketch | T0 | Main | todo | not reviewed |
| T6 | Q5 AI use | Statement | T2–T5 | User + Main | todo | not reviewed |
| T7 | Assemble submission | PDF + `.py` | T1–T6 | Main | todo | not reviewed |
| T8 | Final review | Checked submission, summary | T7 | Main + User | todo | not reviewed |

Order: T2 → T3 → T4 → T5 → T6 → T7 → T8. T2–T5 have no dependencies on each other and may run in parallel. T1 blocks only file naming (T7) and the Q3 choice.

## Subtasks

### T2: Q2 (code + 100 words)
- [x] T2.0 Analyse sample, compare approaches; user chose standard library only, no agentic flow
- [x] T2.1 Fix the input and return interface of `route`
- [x] T2.2 Transcribe the 24-row sample and check it against the PDF (matches a second, independent transcription)
- [x] T2.3 Write two or more tests, including threshold equality and missing confidence
- [x] T2.4 Implement `route` (standard library only): `submission/q2_route.py`
- [x] T2.5 Run at 0.6, 0.7, 0.8, 0.9 and capture the real output: `submission/q2_answer.md`
- [x] T2.6 Hand-check one threshold against the data (0.8: 14 auto, wrong E09 and E11)
- [x] T2.7 Write the launch policy (99 words, counted by script)
- [x] T2.8 Describe two failing-case tests, one line each
- [x] T2.9 Review: python-reviewer PASS; mutation check shows both tests catch careless versions
- [ ] T2.10 User walkthrough and confirms policy wording; rehearse constraint changes
- [x] T2.11 Review fixes 1, 3, 4, 5: REFUND wording, threshold check moved into `route_by_category`, counters built from the policy, README encoding

### T3: Q1 (150 words + working)
- [ ] T3.1 State token assumptions with units
- [ ] T3.2 Tokens per day
- [ ] T3.3 Monthly cost of A and of B (including GPU utilisation and peak load)
- [ ] T3.4 Recommend one
- [ ] T3.5 Name the 2× assumption most likely to flip it, and test it numerically
- [ ] T3.6 Review: recompute, count words

### T4: Q3 (120 words each)
- [ ] T4.1 Choose two statements
- [ ] T4.2 Draft each: agree or not, mechanism, action or check
- [ ] T4.3 Review: technical accuracy, word count

### T5: Q4 (250 words)
- [ ] T5.1 Ordered steps marked LLM / code / human
- [ ] T5.2 One thing not automated in v1, with reason
- [ ] T5.3 One metric and how to measure it at two weeks
- [ ] T5.4 Most likely silent failure
- [ ] T5.5 Review: data residency, no labelled data, 3 weeks, one engineer, ops trust; word count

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
