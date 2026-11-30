# Q3 interview notes (not submitted)

Prep for explaining the Q3 answers without AI. The submitted text is in `submission/q3_answer.md`.

## Why statements 1 and 4

- Both ask what happens inside the model: how the next word is chosen (1) and what a very long input costs and does to accuracy (4).
- Neither repeats another answer. Statement 5 overlaps Q4's split of work between LLM, code and human. Statement 3 overlaps Q2's evaluation reasoning. Statement 2 is about the same policy bot as 4, but with less to calculate.

## Statement 1: temperature 0

- **The chain of steps:** the model produces a score (logit) for every token in its vocabulary. Dividing by the temperature T and applying softmax turns the scores into probabilities. As T approaches 0 the top token's probability approaches 1, so decoding becomes greedy: always pick the top token.
- **Why outputs still vary:**
  - Floating-point addition gives slightly different results depending on the order of operations. Servers batch requests together, and the batch size changes that order.
  - When two tokens are almost tied, the winner can flip. Every token after it then changes.
  - Hosted models can also change behind the same name.
- **Real point:** repeatable is not the same as correct. Testing must cover the range of inputs, not one input.
- **Likely follow-ups:**
  - *"Can you divide by zero?"* No. Implementations treat temperature 0 as a special case and take the top token directly (argmax).
  - *"So should we use temperature 0?"* For factual answers, yes: it reduces variety. But still test widely.
  - *"How many test questions?"* Start with about 100 real questions across intents and phrasings, then grow the set with every bug found.
  - *"How do you score free text?"* Check the key facts against expected answers. Use human review for a sample, or an LLM grader checked against humans.

## Statement 4: long context instead of retrieval

- **Arithmetic** (assumption: about 5,000 tokens per document):
  - Full context: 300 × 5,000 = 1.5M tokens per question. At ₹100 per million that is ₹150.
  - Retrieval: 5 passages × about 1,000 tokens = 5,000 tokens, about ₹0.50.
  - So full context costs 300 times as much.
- **Delay:** the model must process the whole input before it writes the first word, and attention work grows faster than input length.
- **Accuracy:**
  - Recall is weaker for facts buried in the middle of very long inputs.
  - Many near-identical policy versions compete for attention, so the bot may answer correctly for the wrong plan.
- **Extra argument (no room in the answer):** 1.5M tokens is more than most models' context windows can hold, so the premise may not hold at all.
- **Fair concession:** prompt caching (reusing the processed documents) cuts cost and delay a lot. It does not fix the confusion between similar policies.
- **Likely follow-ups:**
  - *"What if there were only 10 documents?"* Then full context may be fine. Test it against the same 100 questions.
  - *"How would you build retrieval?"* Filter by the customer's policy ID first. Split documents by clause, not fixed length. Return the clause with its citation.
  - *"How do you know retrieval works?"* Measure whether the right clause is in the top results on the labelled questions, separately from whether the final answer is right.

## The other three statements (in case they are asked)

- **2. Fine-tune instead of retrieval:**
  - Disagree. Fine-tuning changes style more reliably than it adds facts. It cannot cite a clause, and it must be redone whenever a policy changes.
  - First find where the bot fails: is the right clause retrieved but misread, or not retrieved at all?
- **3. 95% accuracy, so ready:**
  - Disagree. It depends on what the 5% are (a wrong claim decision costs far more than a wrong greeting), whether the test set looks like real traffic, and the base rates of each class.
  - Check errors by type and cost, compare with human performance, and run in shadow mode first.
- **5. LLM calculates the claim amount:**
  - Disagree. The model predicts likely text and does not run arithmetic or rules. Sub-limits, co-pay, deductibles and room-rent rules are fixed logic.
  - Use the LLM to extract the inputs with citations. Code computes the amount, and a human approves.
