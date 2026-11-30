# Q4. Mini design: the claim document checker

<!-- answer:start -->
**1. Steps** (all hosted in India)

1. Store uploads encrypted; check file type, size, duplicates. *Code*
2. Check blur and brightness; unreadable photos trigger a re-upload prompt. *Code*
3. Extract text with self-hosted OCR. *Code*
4. Classify pages; extract patient name and admission and discharge dates, each with its exact quote, or "not found". Open-weight model. *LLM*
5. Verify quotes exist in the OCR text; tick required documents; match names across documents and to policy members, allowing spelling variants; check dates fall inside cover. *Code*
6. Show a green/amber/red checklist with page and quote; anything uncertain is amber. *Code*
7. Executive decides; decisions become labels. *Human*

Rollout: in week 3, executives label 100 past claims as a test set; launch in shadow mode, advising only.

**2. Not automated:** asking customers for missing documents. The error rate is unknown, a false "missing" flag delays a patient's money, and executives must trust it first.

**3. Metric:** false all-clear rate: the share of all-green claims with a real problem. Weekly, an executive who cannot see the result re-checks 100 random green claims (assumed available). Target: under 2% of the 200 audited by week two.

**4. Silent failure:** the model returns a plausible wrong value, such as the policyholder's name instead of the patient's. The quote is real, so checks can pass, and executives gradually stop reading greens. Only the blind audit catches it.
<!-- answer:end -->

![Review screen wireframe; numbers match the steps above](q4_wireframe.png)

*Wireframe essence: the LLM reads and quotes, code checks, and a human decides, with evidence beside every result.*
