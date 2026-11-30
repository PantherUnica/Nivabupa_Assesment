"""Build the Q1 Excel model and Word study notes. Not part of the submission .py.

Run: python build_q1.py   (needs openpyxl and python-docx)
"""
from math import ceil
from pathlib import Path

from docx import Document
from docx.shared import Pt, Inches
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.workbook.defined_name import DefinedName

HERE = Path(__file__).parent

# (name, label, value, unit, source)
INPUTS = [
    ("calls_per_day", "Calls per day", 30000, "calls/day", "Paper"),
    ("minutes_per_call", "Average call length", 5, "min/call", "Paper"),
    ("words_per_min", "Words spoken (both sides)", 150, "words/min", "Assumption"),
    ("tokens_per_word", "Tokens per word (English)", 4 / 3, "tokens/word", "Assumption"),
    ("prompt_tokens", "Instructions sent with each call", 200, "tokens/call", "Assumption"),
    ("output_tokens", "Summary length", 150, "tokens/call", "Assumption"),
    ("days_per_month", "Days per month", 30, "days/month", "Assumption"),
    ("price_in", "API input price", 100, "₹/million tokens", "Paper"),
    ("price_out", "API output price", 400, "₹/million tokens", "Paper"),
    ("gpu_price", "GPU rent", 250, "₹/GPU-hour", "Paper"),
    ("gpu_tps", "GPU throughput (input + output)", 2000, "tokens/s", "Paper"),
    ("gpu_hours", "Hours billed per GPU (calls arrive in these hours)", 12, "hours/day", "Assumption"),
    ("min_gpus", "GPUs rented (one spare: peak headroom and failure)", 2, "GPUs", "Assumption"),
    ("peak_factor", "Peak hour load vs average", 2, "x", "Assumption"),
]
BASE = {name: value for name, _, value, _, _ in INPUTS}


def model(**changes):
    """Independent Python version of the spreadsheet formulas."""
    v = {**BASE, **changes}
    transcript = v["minutes_per_call"] * v["words_per_min"] * v["tokens_per_word"]
    in_call = transcript + v["prompt_tokens"]
    call = in_call + v["output_tokens"]
    in_day = v["calls_per_day"] * in_call
    out_day = v["calls_per_day"] * v["output_tokens"]
    day = in_day + out_day
    a_day = (in_day * v["price_in"] + out_day * v["price_out"]) / 1e6
    a_month = a_day * v["days_per_month"]
    peak = v["calls_per_day"] / v["gpu_hours"] * v["peak_factor"] * call / 3600
    gpus = max(v["min_gpus"], ceil(peak / v["gpu_tps"]))
    b_month = gpus * v["gpu_hours"] * v["gpu_price"] * v["days_per_month"]
    busy = day / v["gpu_tps"] / 3600
    a_per_m = a_day / (day / 1e6)
    gpu_per_m = v["gpu_price"] / (v["gpu_tps"] * 3600 / 1e6)
    return dict(
        transcript=transcript, in_call=in_call, call=call, in_day=in_day, out_day=out_day,
        day=day, a_day=a_day, a_month=a_month, a_call=a_day / v["calls_per_day"],
        busy=busy, peak=peak, peak_util=peak / v["gpu_tps"], gpus=gpus, b_month=b_month,
        b_call=b_month / v["days_per_month"] / v["calls_per_day"],
        util=busy / (gpus * v["gpu_hours"]), a_per_m=a_per_m, gpu_per_m=gpu_per_m,
        be_util=gpu_per_m / a_per_m, be_hours=a_day / v["gpu_price"],
        be_calls=b_month / v["days_per_month"] / (a_day / v["calls_per_day"]),
        winner="A (API)" if a_month < b_month else "B (GPU)" if a_month > b_month else "Tie",
    )


# (key, label, Excel formula, unit, number format)
MODEL_ROWS = [
    ("transcript", "Transcript tokens per call", "=minutes_per_call*words_per_min*tokens_per_word", "tokens/call", "#,##0"),
    ("in_call", "Input tokens per call", "=transcript+prompt_tokens", "tokens/call", "#,##0"),
    ("call", "Total tokens per call", "=in_call+output_tokens", "tokens/call", "#,##0"),
    ("in_day", "Input tokens per day", "=calls_per_day*in_call", "tokens/day", "#,##0"),
    ("out_day", "Output tokens per day", "=calls_per_day*output_tokens", "tokens/day", "#,##0"),
    ("day", "Total tokens per day", "=in_day+out_day", "tokens/day", "#,##0"),
    ("a_day", "A: API cost per day", "=(in_day*price_in+out_day*price_out)/1000000", "₹/day", "#,##0"),
    ("a_month", "A: API cost per month", "=a_day*days_per_month", "₹/month", "#,##0"),
    ("a_call", "A: cost per call", "=a_day/calls_per_day", "₹/call", "0.000"),
    ("busy", "GPU busy time needed", "=day/gpu_tps/3600", "GPU-hours/day", "0.000"),
    ("peak", "Peak load", "=calls_per_day/gpu_hours*peak_factor*call/3600", "tokens/s", "#,##0"),
    ("peak_util", "Peak load vs one GPU", "=peak/gpu_tps", "%", "0%"),
    ("gpus", "GPUs rented", "=MAX(min_gpus,ROUNDUP(peak/gpu_tps,0))", "GPUs", "0"),
    ("b_month", "B: GPU cost per month", "=gpus*gpu_hours*gpu_price*days_per_month", "₹/month", "#,##0"),
    ("b_call", "B: cost per call", "=b_month/days_per_month/calls_per_day", "₹/call", "0.000"),
    ("util", "B: share of billed time that is busy", "=busy/(gpus*gpu_hours)", "%", "0.0%"),
    ("a_per_m", "A: blended price", "=a_day/(day/1000000)", "₹/million tokens", "0.0"),
    ("gpu_per_m", "B: price if GPU were 100% busy", "=gpu_price/(gpu_tps*3600/1000000)", "₹/million tokens", "0.00"),
    ("be_util", "Break-even utilisation (B wins above)", "=gpu_per_m/a_per_m", "%", "0.0%"),
    ("be_hours", "Break-even billed GPU-hours (B wins below)", "=a_day/gpu_price", "GPU-hours/day", "0.0"),
    ("be_calls", "Break-even calls per day (B wins above)", "=b_month/days_per_month/a_call", "calls/day", "#,##0"),
    ("winner", "Cheaper option", '=IF(a_month<b_month,"A (API)",IF(a_month>b_month,"B (GPU)","Tie"))', "", "General"),
]

# (label, hours billed per day across all GPUs)
GPU_SCENARIOS = [
    ("Floor: pay only for busy time (not achievable)", None),
    ("1 GPU x 6 h (only if summaries can wait for a batch)", 6),
    ("1 GPU x 12 h (no spare; 94% loaded at peak)", 12),
    ("2 GPUs x 12 h (base: spare for peaks and failure)", 24),
    ("1 GPU x 24 h (calls round the clock, no spare)", 24),
]

# (input name, label) varied one at a time
SENSITIVITY = [
    ("words_per_min", "Words per minute"),
    ("tokens_per_word", "Tokens per word (language)"),
    ("output_tokens", "Summary length"),
    ("prompt_tokens", "Prompt length"),
    ("calls_per_day", "Calls per day"),
    ("price_in", "API input price"),
    ("price_out", "API output price"),
    ("gpu_price", "GPU rent"),
    ("gpu_tps", "GPU throughput"),
    ("gpu_hours", "Billed hours per GPU"),
    ("min_gpus", "Minimum GPUs"),
    ("peak_factor", "Peak factor"),
]


def skipped(name, mult):
    """Cases that cannot exist: more than 24 h in a day, or half a GPU."""
    return (name == "gpu_hours" and BASE[name] * mult > 24) or (name == "min_gpus" and BASE[name] * mult < 1)


HEAD_FILL = PatternFill("solid", fgColor="1F4E78")
INPUT_FILL = PatternFill("solid", fgColor="FFF2CC")


def header(ws, row, titles):
    for col, title in enumerate(titles, 1):
        cell = ws.cell(row, col, title)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = HEAD_FILL
        cell.alignment = Alignment(wrap_text=True, vertical="top")


def widths(ws, sizes):
    for letter, size in sizes.items():
        ws.column_dimensions[letter].width = size


def build_excel(path):
    wb = Workbook()

    ws = wb.active
    ws.title = "Inputs"
    header(ws, 1, ["Input (yellow cells are editable)", "Value", "Unit", "Source"])
    for row, (name, label, value, unit, source) in enumerate(INPUTS, 2):
        ws.append([label, "=4/3" if name == "tokens_per_word" else value, unit, source])
        ws.cell(row, 2).fill = INPUT_FILL
        ws.cell(row, 2).number_format = "0.00" if name == "tokens_per_word" else "#,##0"
        wb.defined_names[name] = DefinedName(name, attr_text=f"Inputs!$B${row}")
    widths(ws, {"A": 52, "B": 12, "C": 18, "D": 12})

    ws = wb.create_sheet("Model")
    header(ws, 1, ["Result", "Value", "Unit", "Formula"])
    for row, (key, label, formula, unit, fmt) in enumerate(MODEL_ROWS, 2):
        ws.append([label, formula, unit, "'" + formula[1:]])
        ws.cell(row, 2).number_format = fmt
        wb.defined_names[key] = DefinedName(key, attr_text=f"Model!$B${row}")
    start = len(MODEL_ROWS) + 4
    header(ws, start, ["GPU rental scenario (option B)", "₹/month", "Billed GPU-hours/day", "Cheaper than A?"])
    for row, (label, hours) in enumerate(GPU_SCENARIOS, start + 1):
        ws.append([label, f"=C{row}*gpu_price*days_per_month", "=busy" if hours is None else hours,
                   f'=IF(B{row}<a_month,"Yes, B wins",IF(B{row}>a_month,"No, A wins","Tie"))'])
        ws.cell(row, 2).number_format = "#,##0"
        ws.cell(row, 3).number_format = "0.0"
    widths(ws, {"A": 52, "B": 16, "C": 22, "D": 66})

    ws = wb.create_sheet("Sensitivity")
    names = [row[0] for row in INPUTS]
    header(ws, 1, ["Assumption changed", "Multiplier", *names,
                   "Peak tokens/s", "GPUs", "A ₹/month", "B ₹/month", "Cheaper"])
    cases = [("Base case", None, 1)] + [
        (label, name, mult) for name, label in SENSITIVITY for mult in (0.5, 2)
        if not skipped(name, mult)]
    for row, (label, changed, mult) in enumerate(cases, 2):
        values = [f"={n}*$B{row}" if n == changed else f"={n}" for n in names]
        ref = {n: f"{ws.cell(1, i).column_letter}{row}" for i, n in enumerate(names, 3)}
        n_cols = 3 + len(names)
        peak, gpus, a, b = (f"{ws.cell(1, n_cols + i).column_letter}{row}" for i in range(4))
        r = ref
        in_call = f"({r['minutes_per_call']}*{r['words_per_min']}*{r['tokens_per_word']}+{r['prompt_tokens']})"
        ws.append([
            label, mult, *values,
            f"={r['calls_per_day']}/{r['gpu_hours']}*{r['peak_factor']}*({in_call}+{r['output_tokens']})/3600",
            f"=MAX({r['min_gpus']},ROUNDUP({peak}/{r['gpu_tps']},0))",
            f"={r['calls_per_day']}*({in_call}*{r['price_in']}+{r['output_tokens']}*{r['price_out']})/1000000*{r['days_per_month']}",
            f"={gpus}*{r['gpu_hours']}*{r['gpu_price']}*{r['days_per_month']}",
            f'=IF({a}<{b},"A (API)",IF({a}>{b},"B (GPU)","Tie"))',
        ])
        for cell in ws[row][2:-1]:
            cell.number_format = "#,##0.##" if cell.column == 2 + names.index("tokens_per_word") + 1 else "#,##0"
    widths(ws, {"A": 30, "B": 11})
    for i in range(3, 3 + len(names) + 5):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = 15
    ws.row_dimensions[1].height = 30
    ws.freeze_panes = "C2"

    for sheet in wb.worksheets:
        sheet.page_setup.orientation = "landscape"
        sheet.page_setup.fitToWidth = 1
        sheet.page_setup.fitToHeight = 0
        sheet.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(path)


def rs(value):
    """Indian digit grouping: 162000 -> ₹1,62,000."""
    s = f"{round(value):d}"
    head, tail = s[:-3], s[-3:]
    groups = []
    while head:
        groups.insert(0, head[-2:])
        head = head[:-2]
    return "₹" + ",".join(groups + [tail])


def table(doc, rows, widths_in):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Light Grid Accent 1"
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            cell = t.cell(i, j)
            cell.text = str(value)
            cell.width = Inches(widths_in[j])
            for run in cell.paragraphs[0].runs:
                run.font.size = Pt(9)
    doc.add_paragraph()


def build_docx(path):
    m = model()
    hours = BASE["gpu_hours"]
    twice = model(tokens_per_word=BASE["tokens_per_word"] * 2)
    one_gpu = model(min_gpus=1)                       # the "no spare" configuration
    all_day = model(gpu_hours=24, min_gpus=1)
    tie_tokens = model(words_per_min=BASE["words_per_min"] * 1.2)
    lead = m["b_month"] - m["a_month"]
    doc = Document()
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(10.5)
    h, p = doc.add_heading, doc.add_paragraph

    def bullets(items):
        for item in items:
            p(item, style="List Bullet")

    h("Q1 study notes: summarising calls with a hosted API or a rented GPU", 0)
    p("Study notes for the candidate. All figures are made-up exercise data plus the stated assumptions. "
      "The short submission answer is kept separately in submission/q1_answer.md.")

    h("1. The four answers", 1)
    bullets([
        f"Tokens per day: {m['day']/1e6:.1f} million ({m['in_day']/1e6:.0f}M input, {m['out_day']/1e6:.1f}M output).",
        f"Monthly cost: A {rs(m['a_month'])}; B {rs(m['b_month'])} with two GPUs for the {hours} hours calls arrive "
        f"(one GPU alone would run at {one_gpu['peak_util']:.0%} at peak with no spare).",
        f"Recommendation: A, {1 - m['a_month'] / m['b_month']:.0%} cheaper, no model to operate, and cost that grows "
        "smoothly with volume. Assumes an India-hosted API under a data agreement.",
        f"Flip assumption: tokens per word (1.33, English). Hindi or Hinglish transcripts can need about twice as many; "
        f"then A is {rs(twice['a_month'])} and B wins at {rs(twice['b_month'])}.",
    ])

    h("2. The question", 1)
    p("Transcripts already exist, so only the summarisation step is costed. Find tokens per day, the monthly cost "
      "of each option, one recommendation, and the assumption that would flip it if wrong by a factor of two.")

    h("3. Approaches considered", 1)
    table(doc, [
        ["Approach", "For", "Against", "Verdict"],
        ["Hosted API", "Pay per token; no operations; handles peaks", "Highest price per token; data goes to the provider", "Chosen for launch"],
        ["GPU rented 24 h", "No data sent to a model API; fixed bill", "Idle half the day; one GPU has no spare", "Only if calls arrive round the clock"],
        ["GPU rented only in call hours", "Cheapest per token at high volume", "One GPU is 94% loaded at peak, so two are needed", "Switch when A costs more than two GPUs"],
        ["GPU run as a short batch", "Very cheap", "Summaries are late for the agent", "Only if delay is acceptable"],
        ["GPU base load plus API overflow", "High GPU use with peak cover", "Two systems to build and monitor", "Too complex for now"],
    ], [1.5, 1.8, 2.0, 1.1])

    h("4. Assumptions", 1)
    table(doc, [["Input", "Value", "Unit", "Source"]] +
          [[label, f"{value:,.2f}" if name == "tokens_per_word" else f"{value:,}", unit, source]
           for name, label, value, unit, source in INPUTS], [3.0, 0.8, 1.4, 0.9])
    p(f"Also assumed: calls arrive in a {hours}-hour day; the API is hosted in India under a data agreement and its "
      "rate limits cover the peak; GPU capacity is sized with a spare, not run at the limit.")

    h("5. Working", 1)
    bullets([
        f"Transcript: 5 min × 150 words/min × 4/3 tokens/word = {m['transcript']:,.0f} tokens per call.",
        f"Input: {m['transcript']:,.0f} + 200 prompt = {m['in_call']:,.0f} tokens; output 150; total {m['call']:,.0f} tokens per call.",
        f"Per day: 30,000 × {m['in_call']:,.0f} = {m['in_day']/1e6:.1f} million input; 30,000 × 150 = {m['out_day']/1e6:.1f} million output; total {m['day']/1e6:.1f} million tokens.",
        f"A: {m['in_day']/1e6:.0f} × ₹100 + {m['out_day']/1e6:.1f} × ₹400 = {rs(m['a_day'])} a day; × 30 = {rs(m['a_month'])} a month.",
        f"GPU busy time: {m['day']/1e6:.1f} million ÷ 2,000 tokens/s ÷ 3,600 = {m['busy']:.3f} hours a day.",
        f"Peak: 30,000 calls ÷ {hours} h × 2 × {m['call']:,.0f} tokens ÷ 3,600 = {m['peak']:,.0f} tokens/s, {m['peak_util']:.0%} of one GPU, so a spare is needed.",
        f"B: {m['gpus']} GPUs × {hours} h × ₹250 × 30 = {rs(m['b_month'])} a month.",
    ])

    h("6. Unit economics", 1)
    table(doc, [
        ["Measure", "A: API", f"B: {m['gpus']} GPUs, {hours} h"],
        ["Cost per call", f"₹{m['a_call']:.3f}", f"₹{m['b_call']:.3f}"],
        ["Cost per 1,000 calls", rs(m['a_call'] * 1000), rs(m['b_call'] * 1000)],
        ["Cost per million tokens, as used", f"₹{m['a_per_m']:.1f}", f"₹{m['b_month'] / 30 / (m['day'] / 1e6):.1f}"],
        ["Cost per million tokens, GPU 100% busy", "unchanged", f"₹{m['gpu_per_m']:.2f}"],
        ["How cost grows", "With every token", "In steps of one rented GPU"],
    ], [2.8, 1.6, 1.8])
    p(f"Why: the API charges for tokens, the GPU charges for time. At full use the GPU costs ₹{m['gpu_per_m']:.2f} per million "
      f"tokens against ₹{m['a_per_m']:.1f} for the API, so B wins only when billed time is more than "
      f"{m['be_util']:.1%} busy. Equivalent break-even points:")
    bullets([
        f"Utilisation: {m['be_util']:.1%} (base case is {m['util']:.1%}).",
        f"Billed GPU-hours: B wins below {m['be_hours']:.1f} a day (base case is {m['gpus'] * hours}).",
        f"Call volume: with two GPUs for {hours} h, B wins above {m['be_calls']:,.0f} calls a day (today 30,000).",
    ])

    h("7. GPU rental scenarios", 1)
    rows = [["Scenario", "Billed GPU-hours/day", "B per month", "Cheaper"]]
    for label, billed in GPU_SCENARIOS:
        billed = m["busy"] if billed is None else billed
        cost = billed * 250 * 30
        rows.append([label, f"{billed:g}", rs(cost),
                     "B" if cost < m["a_month"] else "A" if cost > m["a_month"] else "Tie"])
    table(doc, rows, [3.2, 1.1, 1.1, 0.7])

    h("8. Sensitivity: one assumption at a time", 1)
    rows = [["Assumption", "Change", "A per month", "B per month", "Cheaper"]]
    for name, label in SENSITIVITY:
        for mult in (0.5, 2):
            if not skipped(name, mult):
                s = model(**{name: BASE[name] * mult})
                rows.append([label, f"×{mult:g}", rs(s["a_month"]), rs(s["b_month"]), s["winner"]])
    table(doc, rows, [2.4, 0.7, 1.2, 1.2, 0.9])

    h("9. The assumption that would flip the answer", 1)
    p(f"Tokens per word, 1.33 in the base case (English). Indian customer calls are often in Hindi or Hinglish, which "
      f"many tokenisers split into about twice as many tokens. At 2.67, A becomes {rs(twice['a_month'])} while B stays "
      f"{rs(twice['b_month'])} (two GPUs still handle the peak), so B wins.")
    p(f"The lead is thin: about 20% more transcript tokens makes A and B tie at {rs(tie_tokens['a_month'])}; beyond "
      "that B is cheaper. So measure real tokens per call before committing.")
    p(f"Why not GPU count: running one GPU with no spare makes B {rs(one_gpu['b_month'])}, which would win. That is a "
      f"risk choice, not an estimate. One GPU is {one_gpu['peak_util']:.0%} loaded at peak, so about 7% more load, "
      "slower real throughput, or one failure stalls summaries.")
    p(f"Call hours do not flip it: if calls arrive round the clock, one GPU for 24 h is {rs(all_day['b_month'])}, "
      "the same as two GPUs for 12 h.")
    p(f"If asked why not B: its {rs(one_gpu['b_month'])} needs a single GPU at {one_gpu['peak_util']:.0%} with no "
      f"spare. Sized safely it costs {rs(lead)} a month more than A, and it adds a model to run and a quality "
      "risk that A does not have.")

    h("10. Decision rule and next steps", 1)
    bullets([
        "Launch with A, hosted in India under a data agreement.",
        "Measure tokens per call on 1,000 real transcripts (language mix) and calls per hour for two weeks.",
        f"Move to B if A's monthly bill would exceed {rs(m['b_month'])} (two GPUs) and the open-weight model's "
        "summaries pass a quality check on 200 real calls.",
        "Check the data agreement and India hosting before any real transcript is sent.",
    ])

    h("11. Limits", 1)
    bullets([
        "Excluded: engineering and operations effort, taxes, retries, storage and network. These mostly add to B, "
        "which strengthens A.",
        "2,000 tokens/s assumes steady batching; output is usually slower than input. This is why B is sized with a spare.",
        "A rented GPU is not in-house either; both options rely on a provider keeping data in India.",
        "The API's rate limits at peak are assumed, not checked.",
    ])

    h("12. Interview practice: change one constraint", 1)
    table(doc, [
        ["If...", "Then"],
        ["Transcripts are Hindi or Hinglish (2× tokens per word)", f"A {rs(twice['a_month'])} against B {rs(twice['b_month'])}; B."],
        ["You accept one GPU with no spare", f"B {rs(one_gpu['b_month'])}; cheaper, but 94% loaded at peak and no failover."],
        ["Calls arrive round the clock", f"One GPU for 24 h: B {rs(all_day['b_month'])} against A {rs(all_day['a_month'])}; A."],
        ["Calls double to 60,000 a day", f"A {rs(model(calls_per_day=60000)['a_month'])} against B {rs(model(calls_per_day=60000)['b_month'])}; B."],
        ["Calls halve to 15,000 a day", f"A {rs(model(calls_per_day=15000)['a_month'])} against B {rs(model(calls_per_day=15000)['b_month'])}; A clearly."],
        ["Summaries can wait for a nightly batch", f"One GPU for about 6 h costs {rs(6 * 250 * 30)}; B."],
        ["Data may not go to any API", "B regardless of cost, with a spare GPU."],
    ], [2.6, 3.8])
    doc.save(path)


if __name__ == "__main__":
    base = model()
    assert (base["day"], round(base["a_month"]), base["b_month"], base["winner"]) == (40_500_000, 162_000, 180_000, "A (API)"), base
    assert rs(162000) == "₹1,62,000" and rs(42187.5).startswith("₹42,18") and rs(500) == "₹500"
    # Claims written in the notes and the answer.
    assert base["gpus"] == 2 and round(base["peak"]) == 1875                          # one GPU would be 94% at peak
    assert model(tokens_per_word=8 / 3)["winner"] == "B (GPU)" and model(tokens_per_word=8 / 3)["gpus"] == 2  # flip
    assert model(min_gpus=1)["b_month"] == 90_000 and model(min_gpus=1)["winner"] == "B (GPU)"  # no-spare case
    assert model(words_per_min=180)["winner"] == "Tie"                                 # +20% transcript ties
    assert model(gpu_hours=24, min_gpus=1)["b_month"] == 180_000                       # call hours do not flip it
    assert round(base["be_calls"]) == 33_333                                           # B wins above this volume
    assert model(calls_per_day=60000)["winner"] == "B (GPU)" and model(calls_per_day=15000)["winner"] == "A (API)"
    build_excel(HERE / "q1_cost_model.xlsx")
    build_docx(HERE / "q1_analysis.docx")
    print("built q1_cost_model.xlsx and q1_analysis.docx")
