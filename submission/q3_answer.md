# Q3. A teammate says…

## Statement 1: "If we set temperature to 0, the bot will give the same answer every time, so we only need to test each question once."

<!-- answer1:start -->
**Disagree.** At each step the model scores every possible next token, and temperature sets how strongly the pick favours the highest scores. At 0 it takes the top-scoring token, removing sampling randomness. Outputs can still change: floating-point GPU sums can run in different orders by batch size, so two near-tied tokens may swap and later words diverge. Hosted models may also be updated silently.

More importantly, a repeatable answer can still be wrong, and customers phrase one question many ways. One test checks only one phrasing.

**Instead:** build an evaluation set of real phrasings (paraphrases, typos, Hinglish) with expected answers, run each several times, score correctness, pin the model version, and re-run after any prompt, document or model change.
<!-- answer1:end -->

## Statement 4: "Context windows are now big enough to hold all 300 of our policy documents, so we don't need retrieval."

<!-- answer2:start -->
**Disagree.** Without retrieval, every question re-sends all 300 documents: assuming 5,000 tokens each, 1.5 million tokens, roughly ₹150 per question at Q1's price, against ₹0.50 for five 1,000-token passages. Even if everything fits, it is slow: the model processes every token before answering.

Accuracy can also fall: models recall facts less reliably from the middle of very long inputs, and 300 similar policies act as distractors, so the bot may quote the right clause from the wrong plan. Caching cuts cost and delay, not that confusion.

**Check first:** take 100 real questions with known answers and compare accuracy, cost and delay for full context against retrieval. Likely design: filter to the customer's policy, then retrieve its relevant sections.
<!-- answer2:end -->
