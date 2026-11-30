# NBHI AI Lab: AI Engineer I Assignment

Working folder for the assignment. All numbers and data in the paper are made up for the exercise.

## The assignment

| Q | Topic | Required output | Limit | Suggested time |
|---|-------|-----------------|-------|----------------|
| Q1 | Cost of LLM call summarisation: hosted API vs rented GPU | Tokens/day, monthly cost of both, recommendation, most sensitive assumption | 150 words + working | 10 min |
| Q2 | Email routing by confidence threshold | `route(rows, threshold)`, output at 0.6/0.7/0.8/0.9, launch policy, 2 test cases | Code + 100 words | 25 min |
| Q3 | "A teammate says…" (pick 2 of 5) | Agree or not, first-principles reason, what to do or check | 120 words each | 12 min |
| Q4 | Claim document checker design | Steps marked LLM/code/human, one non-automation, one metric, silent failure | 250 words (sketch welcome) | 15 min |
| Q5 | How AI was used | Tools, questions, one correction of the AI | 60 words | 3 min |

Total: 75 minutes (suggested times add to 65, leaving 10 for assembly and checks).

## Submission

- `<roll number>_<name>.pdf`: answers
- `<roll number>_<name>.py`: code

AI tools and the internet are allowed; help from another person is not. An interview will ask the candidate to explain and rework answers without AI.

## Files

| File | Purpose |
|------|---------|
| [CLAUDE.md](CLAUDE.md) | Agent entry point |
| [ground.md](ground.md) | Rules, delegation, review and documentation standards |
| [plot.py](plot.py) | Order of events and execution flow |
| [assumptions.md](assumptions.md) | Approaches, decisions, assumptions, open questions |
| [tasks.md](tasks.md) | Task breakdown and status |
| [notes.md](notes.md) | Progress log and next steps |
| `Assesment_PDF/` | Problem statement and operating protocol (read-only; git-ignored, kept out of the repository) |
| `analysis/` | Q1 study material: Excel cost model, Word notes, and `build_q1.py` that generates both |
| `submission/` | **Final files: `BE22B031_Muskan_Chandani.pdf`, `.docx` (editable) and `.py`**, plus the per-question answer sources (`q1`–`q5_answer.md`, `q4_wireframe.png`). Rebuild with `python analysis/build_submission.py`, then export the .docx to PDF from Word |
| `submission_Q2/` | Q2 code (`q2_route.py`) and answer (`q2_answer.md`) |

## Usage

```
python plot.py
```

Prints the execution flow. Needs Python 3.8 or later, no third-party packages.
