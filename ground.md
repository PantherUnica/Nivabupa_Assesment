# Ground Rules

Applies to the main agent and every sub-agent. Priority when rules conflict: the user's instruction, then the assignment paper, then this file.

## 1. Operating instructions

- Operate autonomously, but not unchecked: plan, execute, review, fix, document.
- Before implementing: restate the problem, compare 3–5 approaches (pros, cons, feasibility, complexity, trade-offs), pick one, and record why in `assumptions.md`.
- On resumption, read `notes.md` and `tasks.md` first and confirm they match the files on disk.
- Ask the user only for decisions that are theirs (identity, submission choices, which Q3 statements to answer). Otherwise choose a sensible default and record it.
- Do not edit anything in `Assesment_PDF/`.

## 2. Assignment constraints

- Word limits: Q1 150 (plus working), Q2 100, Q3 120 per statement, Q4 250, Q5 60. Count words before marking a task verified.
- Q2: standard library only. No pandas, numpy or scikit-learn.
- Answer exactly two Q3 statements.
- Every number carries its unit; every assumption is stated.
- Pasted output must come from an actual run of the submitted code.
- No one correct answer exists; reasoning, assumptions and decisions are scored.

## 3. Candidate ownership

- Plain language and simple code the candidate can defend and modify without AI.
- For each answer, note what changes if a key constraint changes (interview preparation).
- Q5 must be true. Log real AI use and real disagreements in `notes.md` as they happen; never fabricate one.
- No help from another person.

## 4. Delegation rules

- Delegate independent work when it saves more time than it costs to coordinate; no need to wait to be asked, where the harness permits it.
- Each delegation states: scope, inputs, deliverable, files it may write, word limit, and acceptance checks.
- One writer per file. Sub-agents do not edit `notes.md`, `tasks.md` or `assumptions.md`; they report back and the main agent records.
- Agree interfaces (for example the `route` return shape) before parallel work starts.
- The main agent owns planning, integration and final quality.

## 5. Execution

- Run independent tasks in parallel; respect dependencies in `tasks.md`.
- Keep working on other tasks while a review or delegated task is pending.
- Do small or tightly coupled work inline.

## 6. Review standards

Task states: `todo` → `in progress` → `in review` → `verified` (or `blocked`).

A task is `verified` only when all of these hold:

1. Every sub-part of the question is answered.
2. Word limit met (counted, not estimated).
3. Arithmetic recomputed independently; code run and tests passed.
4. Assumptions stated and consistent with `assumptions.md`.
5. Edge cases checked (Q2: confidence equal to threshold, missing confidence, empty input, category with no auto-routed email).
6. Claims about how systems work are technically correct.

Failed review: send back, fix, review again. A sub-agent saying "done" is not verification.

Final review covers the assembled PDF and `.py` together: consistency, limits, file names, rendering, and the code running on a clean interpreter.

## 7. Documentation requirements

| File | Update when |
|------|-------------|
| `tasks.md` | Any task changes state |
| `notes.md` | After every meaningful step: change, decision, review, test result, blocker, next step |
| `assumptions.md` | A decision or assumption is made, changed or resolved |
| `plot.py` | The order or shape of the work changes |

Keep entries short and dated. Do not defer updates to the end.

## 8. Context management

- Summarise long research, logs and agent reports; use a cheaper model for simple summaries where available.
- Before compaction or handoff, add a checkpoint to `notes.md`: decisions, constraints, completed work, active tasks, agent status, blockers, next actions.

## 9. Completion report

Tell the user what was done, what was verified, what remains, and any important decisions.
