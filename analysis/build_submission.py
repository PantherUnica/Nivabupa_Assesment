"""Assemble the submission: one editable .docx (exported to PDF with Word) and one .py.

Run: python build_submission.py
Reads the answer files in submission/ and submission_Q2/, so they stay the single source of truth.
"""
import re
from pathlib import Path

from docx import Document
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
NAME, ROLL = "Muskan Chandani", "BE22B031"
STEM = f"{ROLL}_{NAME.replace(' ', '_')}"
OUT = ROOT / "submission"
Q2_CODE = ROOT / "submission_Q2" / "q2_route.py"

SOURCES = [
    ("Q1. Estimation", OUT / "q1_answer.md"),
    ("Q2. Coding: route the inbox", ROOT / "submission_Q2" / "q2_answer.md"),
    ("Q3. A teammate says…", OUT / "q3_answer.md"),
    ("Q4. Mini design: the claim document checker", OUT / "q4_answer.md"),
    ("Q5. How I used AI", OUT / "q5_answer.md"),
]


def add_inline(par, text, size=None):
    """Write text with **bold**, *italic* and `code` spans."""
    for part in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", text):
        if not part:
            continue
        if part.startswith("**"):
            run = par.add_run(part[2:-2]); run.bold = True
        elif part.startswith("`"):
            run = par.add_run(part[1:-1]); run.font.name = "Consolas"
        elif part.startswith("*"):
            run = par.add_run(part[1:-1]); run.italic = True
        else:
            run = par.add_run(part)
        if size:
            run.font.size = Pt(size)


def add_code(doc, lines, size=8):
    par = doc.add_paragraph()
    par.paragraph_format.space_after = Pt(6)
    for i, line in enumerate(lines):
        run = par.add_run(line)
        run.font.name, run.font.size = "Consolas", Pt(size)
        if i < len(lines) - 1:
            run.add_break()


def add_table(doc, rows):
    table = doc.add_table(rows=len(rows), cols=len(rows[0]))
    table.style = "Light Grid Accent 1"
    for i, row in enumerate(rows):
        for j, value in enumerate(row):
            cell = table.cell(i, j)
            cell.text = ""
            add_inline(cell.paragraphs[0], value, size=9)
    doc.add_paragraph()


def render(doc, md, base_dir):
    """Minimal Markdown renderer for the answer files (headings, lists, tables, code, images)."""
    lines = md.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line or line.startswith("<!--") or line.startswith("# "):
            i += 1
        elif line.startswith("```"):
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            add_code(doc, lines[i + 1:j])
            i = j + 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip("|").split("|")]
                if not all(set(c) <= set("-: ") for c in cells):
                    rows.append(cells)
                i += 1
            add_table(doc, rows)
        elif line.startswith("## "):
            doc.add_heading(line[3:].replace("`", ""), level=2)
            i += 1
        elif m := re.match(r"!\[[^\]]*\]\(([^)]+)\)", line):
            doc.add_picture(str(base_dir / m.group(1)), width=Cm(17))
            i += 1
        elif line.startswith("- "):
            add_inline(doc.add_paragraph(style="List Bullet"), line[2:])
            i += 1
        elif m := re.match(r"(\d+)\. (.*)", line):
            par = doc.add_paragraph()
            par.paragraph_format.left_indent = Cm(0.6)
            par.paragraph_format.first_line_indent = Cm(-0.6)
            par.paragraph_format.space_after = Pt(3)
            add_inline(par, f"{m.group(1)}.\t{m.group(2)}")
            i += 1
        else:
            add_inline(doc.add_paragraph(), line)
            i += 1


def build_docx(path):
    doc = Document()
    for section in doc.sections:
        section.top_margin = section.bottom_margin = Cm(1.8)
        section.left_margin = section.right_margin = Cm(2)
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(10.5)

    doc.add_heading("NBHI AI Lab: AI Engineer I assignment", 0)
    info = doc.add_paragraph()
    add_inline(info, f"**{NAME}** · Roll number **{ROLL}**")
    note = doc.add_paragraph()
    add_inline(note, f"Code: `{STEM}.py` (Python standard library only; running it executes the tests, then prints "
                     "the Q2 output shown below). All figures use the paper's made-up data plus the assumptions stated.")
    for run in note.runs:
        run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    for n, (title, src) in enumerate(SOURCES):
        heading = doc.add_heading(title, level=1)
        heading.paragraph_format.page_break_before = n > 0  # no blank page when a question fills its page
        md = src.read_text(encoding="utf-8").replace(
            "See `q2_route.py`.",
            f"`{STEM}.py` implements `route(rows, threshold)` with the standard library only. A blank or invalid "
            "confidence goes to the manual queue; \"at or above\" means `>=`. Full listing in the appendix.")
        render(doc, md, src.parent)

    doc.add_heading(f"Appendix: {STEM}.py", level=1).paragraph_format.page_break_before = True
    add_code(doc, (OUT / f"{STEM}.py").read_text(encoding="utf-8").splitlines(), size=7.5)
    doc.save(path)


def build_py(path):
    code = Q2_CODE.read_text(encoding="utf-8-sig")
    header = f'"""Q2: route the inbox. {NAME}, {ROLL}. Standard library only.\n\nRun: python {path.name}'
    code = code.replace('"""Q2: route the inbox. Standard library only.\n\nRun: python q2_route.py', header, 1)
    assert NAME in code, "docstring header not replaced"
    path.write_text(code, encoding="utf-8")


if __name__ == "__main__":
    build_py(OUT / f"{STEM}.py")
    build_docx(OUT / f"{STEM}.docx")
    print("built", f"{STEM}.py", f"{STEM}.docx")
