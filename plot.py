"""Execution flow of the assignment project.

Run `python plot.py` to see what happens, in what order, and why.
This file describes the work. Live status is in tasks.md and notes.md.
It is not the submission code.
"""

# (task id, title, depends on, what happens, output)
FLOW = [
    ("T0", "Set up project", [],
     ["Read the assignment paper and the operating protocol",
      "Create CLAUDE.md, README.md, ground.md, assumptions.md, tasks.md, notes.md, plot.py"],
     "Project files"),
    ("T1", "Confirm inputs with the user", ["T0"],
     ["Roll number and name, timer status, Q3 choice, PDF method"],
     "Open questions resolved in assumptions.md"),
    ("T2", "Q2: route the inbox", ["T0"],
     ["Fix the route() interface, then write tests",
      "Implement with the standard library only",
      "Run at thresholds 0.6, 0.7, 0.8, 0.9",
      "Recommend a launch policy and explain two failing cases"],
     "Code, real output, <=100 words, 2 test cases"),
    ("T3", "Q1: estimate cost", ["T0"],
     ["State token assumptions with units",
      "Compute tokens/day and monthly cost of both options",
      "Recommend one and name the most sensitive assumption"],
     "<=150 words plus working"),
    ("T4", "Q3: assess two statements", ["T0"],
     ["Pick two", "Agree or not, explain the mechanism, say what to do or check"],
     "2 answers, <=120 words each"),
    ("T5", "Q4: design the document checker", ["T0"],
     ["Order the steps and mark LLM / code / human",
      "State what stays manual, one metric, the likely silent failure"],
     "<=250 words, optional sketch"),
    ("T6", "Q5: state AI use", ["T2", "T3", "T4", "T5"],
     ["Summarise the real AI-use log; user confirms"],
     "<=60 words"),
    ("T7", "Assemble submission", ["T1", "T6"],
     ["Build the PDF and final .py, both named <roll number>_<name>"],
     "submission/ files"),
    ("T8", "Final review", ["T7"],
     ["Check limits, completeness, consistency, fresh code run",
      "Rehearse changed-constraint questions without AI",
      "Update docs and report to the user"],
     "Verified submission"),
]

LOOP = ("For every task: do -> review against ground.md section 6 -> fix and "
        "re-review -> mark verified in tasks.md -> log in notes.md")


def check_order(flow):
    """Fail if any step is listed before something it depends on."""
    seen = set()
    for task_id, _, depends_on, _, _ in flow:
        missing = [d for d in depends_on if d not in seen]
        if missing:
            raise ValueError(f"{task_id} listed before its dependencies: {missing}")
        seen.add(task_id)


def main():
    check_order(FLOW)
    print(LOOP)
    for task_id, title, depends_on, actions, output in FLOW:
        after = ", ".join(depends_on) or "start"
        print(f"\n{task_id}  {title}  (after: {after})")
        for number, action in enumerate(actions, 1):
            print(f"    {number}. {action}")
        print(f"    Output: {output}")
    print("\nParallel-safe: T2, T3, T4, T5 (shared assumptions go in assumptions.md)")


if __name__ == "__main__":
    main()
