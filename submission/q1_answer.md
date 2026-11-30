# Q1. Estimation

<!-- answer:start -->
1. **Tokens per day:** 30,000 calls × 1,350 tokens (1,000 transcript, 200 prompt, 150 summary) = 40.5 million (36M input, 4.5M output). Assumes 150 words/min across both speakers, 1.33 tokens/word.
2. **Monthly cost (30 days):** A = ₹1,62,000 (₹0.18 per call). B = ₹1,80,000: two GPUs for the 12 hours calls arrive. One alone would run at 94% at peak with no spare, so a second covers peaks and failure.
3. **Recommend A**, assuming an India-hosted API under a data agreement. It is 10% cheaper, needs no model operations, and cost grows smoothly with volume. B wins once A's bill exceeds ₹1,80,000 (about 33,000+ calls a day). Pilot A, measure real tokens per call, then re-check.
4. **Flip assumption:** tokens per word (1.33). Hindi or Hinglish transcripts can need about twice as many; A then rises to ₹2,52,000 and B wins.
<!-- answer:end -->

## Working

| Assumption | Value | Unit |
|---|---|---|
| Calls | 30,000 | calls/day (paper) |
| Call length | 5 | min/call (paper) |
| API input price | ₹100 | per million input tokens (paper) |
| API output price | ₹400 | per million output tokens (paper) |
| GPU rent | ₹250 | per GPU-hour (paper) |
| GPU throughput | 2,000 | tokens/s per GPU, input + output (paper) |
| Speech rate | 150 | words/min |
| Tokenisation | 4/3 | tokens/word (English) |
| Prompt | 200 | tokens/call |
| Summary | 150 | tokens/call |
| Month | 30 | days |
| Call hours = GPU rental | 12 | hours/day |
| Peak load | 2 | × average over the 12 hours |
| GPUs | 2 | GPUs (one spare for peaks and failure) |

- Transcript = 5 min × 150 words/min × 4/3 tokens/word = 1,000 tokens/call
- Input = 1,000 + 200 = 1,200 tokens/call; output = 150; total = 1,350 tokens/call
- Per day: input 30,000 × 1,200 = 36M; output 30,000 × 150 = 4.5M; total 40.5M tokens/day
- A = (36 × ₹100 + 4.5 × ₹400) per day = ₹5,400/day × 30 = **₹1,62,000/month**
- GPU busy = 40.5M tokens ÷ 2,000 tokens/s ÷ 3,600 s/h = 5.625 h/day
- Peak = 30,000 ÷ 12 h × 2 × 1,350 tokens ÷ 3,600 s = 1,875 tokens/s = 94% of one GPU → a spare is needed
- B = 2 GPUs × 12 h × ₹250/h × 30 = **₹1,80,000/month**
- One GPU with no spare would be ₹90,000, but about 7% more load, slower real throughput or one failure stalls summaries
- Break-even: B wins above 33,333 calls/day (₹1,80,000 ÷ 30 ÷ ₹0.18)
- Flip: tokens/word 1.33 → 2.67 → transcript 2,000, input 2,200/call → A = ₹2,52,000 > B ₹1,80,000 (peak 3,264 tokens/s fits two GPUs)
- Thin lead: about 20% more transcript tokens makes A = B = ₹1,80,000
- Excluded: engineering and operations effort, taxes, retries; these mostly add to B
