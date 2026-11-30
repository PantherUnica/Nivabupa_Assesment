# Assumptions and Decisions

## Problem restatement

Produce, for a health-insurer scenario, one PDF answering five questions (cost estimation, confidence-based email routing, two critiques of teammate claims, a claim document checker design, an AI-use statement) plus one standard-library Python file, within the word limits, in a form the candidate can explain and rework unaided.

## Approach options (how to produce the submission)

| # | Approach | Pros | Cons | Complexity | Feasibility |
|---|----------|------|------|------------|-------------|
| A | Strict order Q1→Q5, one pass | Simple, no coordination | A slow question squeezes later ones; review comes late | Low | High |
| B | Code first (Q2), then the written answers | Secures the largest block early; real output feeds the justification | Written answers still serial | Low | High |
| C | One sub-agent per question in parallel, then merge | Fastest drafting | Uneven voice and assumptions; heavy review; candidate learns least | High | Medium |
| D | Dependency-ordered, review gate per question: Q2 first, then Q1, Q3, Q4; Q5 and assembly last | Early errors caught; consistent assumptions; candidate can follow each step | Slower than C | Medium | High |
| E | Candidate drafts, AI only reviews | Strongest interview ownership | Slowest; time risk | Low | Medium |

## Selected approach: D

- Q2 carries the most suggested time (25 min) and is the only part with runnable evidence.
- The work is small and coupled, so parallel agents would cost more to coordinate and review than they save. Independent checks (arithmetic, tests, word counts) can still run alongside drafting.
- A review gate per question keeps every answer understood before moving on, which the interview requires.

Status: proposed on 2026-11-30, open to the user changing it.

## Working assumptions

| ID | Assumption | Status |
|----|------------|--------|
| W1 | The paper's numbers are taken as given; anything it omits (words per minute, tokens per word, summary length, days per month, GPU utilisation) is chosen and stated in Q1 | Accepted |
| W2 | "At or above a confidence threshold" means `confidence >= threshold` | From paper |
| W3 | A missing confidence (E23 in the sample) goes to the manual queue and is never treated as 0-and-routed or as 1.0 | Proposed |
| W4 | "Wrong team" means auto-routed and `predicted_category != true_category`; manual-queue emails are not counted as wrong | Proposed |
| W5 | `true_category` is correct ground truth | Proposed |
| W6 | 24 emails is too small to estimate error rates precisely; the Q2 policy must say so | Accepted |
| W7 | Q4 customer data stays in India: models and storage must be in an Indian region or self-hosted | From paper |

## Q2 plan (decided 2026-11-30: B, standard library only, no agentic flow, built in `submission/q2_route.py`)

**Restatement:** given emails already tagged with a predicted category and confidence, count what a threshold auto-routes, misroutes and queues, then recommend a launch policy.

| # | Approach | Pros | Cons | Complexity | Fits the paper |
|---|----------|------|------|------------|----------------|
| A | Deterministic `route`, one global threshold | Meets the brief; testable; reproducible | One threshold suits categories badly | Low | Yes |
| B | A, plus per-predicted-category thresholds for the launch policy (`route` unchanged) | Uses the error pattern; still standard library | Thresholds fitted on 24 rows | Low | Yes |
| C | LangChain agent loop that re-checks low-confidence emails | Could shrink the manual queue | Third-party library; non-deterministic; customer data sent to a model; accuracy unmeasured | High | No, not as submitted code |
| D | Single structured LLM call as second opinion, no agent | Cheaper and simpler than C | Same library, data and measurement issues | Medium | No, not as submitted code |
| E | B submitted; C or D as a separate prototype, shadow mode only | Shows agent skill without breaking the rule | Extra time; more to defend in interview | Medium | Yes, if kept out of the submission |

**Recommended: B.** The paper requires the standard library only, and the sample's errors differ by predicted category.

| ID | Q2 assumption | Status |
|----|---------------|--------|
| Q2-1 | `route` returns `auto_routed`, `wrong_team`, `manual_queue`, `by_predicted` (each category: `auto_routed`, `correct`), with all three categories always present | Proposed |
| Q2-2 | Non-numeric, NaN or out-of-range confidence is treated like missing (manual) | Proposed |
| Q2-3 | Manual triage is taken as correct | Proposed |
| Q2-4 | Agent cost ₹300/hour, so ₹15 per manual email (not in the paper) | Proposed |
| Q2-5 | LLM comparison only: 600 input and 50 output tokens per call at Q1's prices, about ₹0.08 per email | Proposed |

## Decisions not yet made

- Q1: token assumptions and recommended option.
- Q3: which two of the five statements.
- Q4: pipeline, what stays manual in v1, success metric.

## Unresolved questions for the user

1. Roll number and name for the file names?
2. Resolved 2026-11-30: ignore the suggested timings; the user's submission deadline is about 12 PM.
3. Which two Q3 statements do you want (or should a recommendation be made)?
4. Preferred way to produce the PDF (Word or Docs export, or generated from Markdown)?
