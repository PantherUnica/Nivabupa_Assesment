# Q4 interview notes (not submitted)

The submitted answer is `submission/q4_answer.md`. The sketch for the PDF is `submission/q4_wireframe.png`, the light version, whose numbers match the answer's steps. The full annotated version, with a key and a "to make it live" list, is `analysis/q4_wireframe_full.png`. Both are built from `analysis/q4_wireframe.html`; add `?light` to the address for the light version.

## Design in one line

The LLM only reads and quotes. Code makes every pass/fail call. A person decides every claim in version 1, and each decision becomes training and test data.

## How each constraint is met

| Constraint | Design answer |
|---|---|
| Data cannot leave India | Storage, OCR and the open-weight model all run on servers in an Indian region. This matches the rented-GPU choice in Q1. |
| No labelled data | Executives label 100 past claims in week 3 as a test set. After launch, every executive decision is logged as a label. |
| Ops won't use it until they trust it | Every result shows its page and quote. The system runs in shadow mode first and never acts on its own. |
| 3 weeks, one engineer | See the plan below. Only proven parts are used: OCR, one model call per page, rules in code. |

## 3-week plan

- **Week 1:** uploads, encrypted storage, the image-quality check, OCR, and a read-only link to policy member names and cover dates.
- **Week 2:** the LLM prompt (output in a fixed JSON format, a quote or "not found" for each field), the quote check, the rules, and the review screen.
- **Week 3:** executives label 100 past claims. Run the system on them, fix the largest errors, then start a two-week shadow run.

## Why these choices

- **Why an LLM for step 4 and not templates?** Every hospital lays out its bills and discharge summaries differently. An LLM reads unfamiliar layouts without labelled training data. Templates would need one per hospital.
- **Why not let the LLM decide pass or fail?** Matching names and dates is exact logic. Code is testable, repeatable and can be audited. This is the same argument as Q3 statement 5.
- **Why OCR before the LLM?** It gives text to check the model's quotes against. Without it, a quote the model made up could not be caught.
- **Is OCR fairly called "code"?** It is a machine-learning model, but a fixed, non-generative one. It is better labelled code than LLM. Say so if asked.

## Likely follow-up questions

- **"Why not auto-request missing documents? Customers would get them faster."** Do it in version 2, once the false-missing rate is measured as low. The only automatic customer message in version 1 is the request to re-upload an unreadable photo, which is low-risk.
- **"Handwritten prescriptions?"** Low OCR confidence shows amber and goes to the executive. Readability, not the content of the prescription, is what is checked.
- **"Spelling variants, initials, Hindi names?"** Normalise case and spacing, allow initials and a small edit distance. Anything below the match threshold is amber, never red.
- **"Why is the target under 2%?"** It is a starting bar to agree with operations. A miss sends a faulty claim onward, which is costly but not fatal, because claims assessors check again later.
- **"Doesn't the quote check catch the wrong-name case?"** No. The policyholder's name really is on the page, so the quote is genuine. The quote check only catches values the model made up. The blind audit is what catches a real quote taken from the wrong field.
- **"What other silent failure is possible?"** A page put in the wrong category, for example a prescription labelled as the discharge summary, would mark a missing document as present. The weekly blind audit of green claims catches this too. Automation bias, where executives stop checking green claims, makes every silent failure worse.
- **"Why 100 claims a week?"** It is cheap: 100 × 3 minutes = 5 hours of one executive's time. If the false all-clear rate is 2% or more, about 2 or more problems would show up per 100.
