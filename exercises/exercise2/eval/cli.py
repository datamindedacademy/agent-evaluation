"""Command line for evaluating the agent.

    uv run eval run --label baseline --repeats 2   # ask, grade with code, report
    uv run eval compare                            # the last two eval runs side by side
    uv run eval grade ../exercise1/runs/<run>.json # do the graders agree with you?
    uv run eval sql "SELECT ..."                   # look up an answer for a new question
"""

import argparse
import sqlite3
from pathlib import Path

from rich.console import Console
from rich.table import Table

from eval import evaluate, stats
from frituur import config, tracing

console = Console()
OUTCOME_MARK = {"pass": "[green]✓[/]", "fail": "[red]✗[/]", "error": "[yellow]![/]"}


def _short(text: str, limit: int) -> str:
    text = text.replace("\n", " ")
    return text if len(text) <= limit else f"{text[:limit]}..."


def _pct(x: float | None) -> str:
    return "-" if x is None else f"{x:.0%}"


CHANGE_MARK = {
    "better": "[green]better[/]",
    "worse": "[red]WORSE[/]",
    "better?": "[dim green]better? (wobbles)[/]",
    "worse?": "[dim red]worse? (wobbles)[/]",
    "": "",
}


def _print_run(run: dict) -> None:
    table = Table("question", "attempts", "passed", "why it failed (first reason)")
    for qid, row in evaluate.per_question(run).items():
        marks = "".join(OUTCOME_MARK[o] for o in row["outcomes"])
        passed = f"{row['passes']}/{row['graded']}" if row["graded"] else "-"
        table.add_row(qid, marks, passed, _short(row["reasons"][0], 70) if row["reasons"] else "")
    console.print(table)
    s, k = run["summary"], run["repeats"]
    flaky = [qid for qid, row in evaluate.per_question(run).items() if stats.flaky(row)]
    console.print(
        f"Pass rate [bold]{_pct(s['pass_rate'])}[/]   pass@{k} {_pct(s['pass_at_k'])}   "
        f"pass^{k} {_pct(s['pass_hat_k'])}   errors {s['errors']}   "
        f"{s['input_tokens']:,} in + {s['output_tokens']:,} out tokens   {s['seconds']}s"
    )
    if flaky:
        console.print(f"Flaky (passed and failed in this run): {', '.join(flaky)}")
    console.print("[dim]✓ pass  ✗ fail  ! error (network, rate limit, provider): not the agent's fault, not counted[/]")


def cmd_run(args: argparse.Namespace) -> None:
    questions = evaluate.load_questions(args.questions)
    if args.only:
        questions = [q for q in questions if q["id"] in args.only]
    if tracing.setup():
        console.print(f"[dim]Tracing to Phoenix at {config.PHOENIX_URL}[/]")
    total = len(questions) * args.repeats
    console.print(f"Asking {len(questions)} questions x {args.repeats} to [bold]{config.MODEL}[/] ({total} runs)...")
    done = []

    def progress(item: dict) -> None:
        done.append(item)
        console.print(f"  {len(done):>3}/{total}  {item['id']} #{item['attempt']}  {OUTCOME_MARK[item['outcome']]}")

    run = evaluate.run_eval(questions, args.label, args.repeats, args.parallel, on_done=progress)
    _print_run(run)
    console.print(f"Saved to [bold]{Path(run['path']).relative_to(config.LAB_DIR)}[/]")
    if run["phoenix_session"]:
        console.print(f"All traces of this run: {run['phoenix_session']}")
    if run.get("phoenix_warning"):
        console.print(f"[yellow]{run['phoenix_warning']}[/]")


def cmd_compare(args: argparse.Namespace) -> None:
    before = evaluate.load_run(args.before or evaluate.latest_eval(skip=1))
    after = evaluate.load_run(args.after or evaluate.latest_eval())
    rows_b, rows_a = evaluate.per_question(before), evaluate.per_question(after)

    def cell(row: dict | None) -> str:
        return f"{row['passes']}/{row['graded']}" if row and row["graded"] else "-"

    table = Table("question", before["label"], after["label"], "")
    for qid in sorted(set(rows_b) | set(rows_a)):
        b, a = rows_b.get(qid), rows_a.get(qid)
        table.add_row(qid, cell(b), cell(a), CHANGE_MARK[stats.question_change(b, a)])
    console.print(table)
    sb, sa = before["summary"], after["summary"]
    for name, key in [("pass rate", "pass_rate"), ("pass@k", "pass_at_k"), ("pass^k", "pass_hat_k")]:
        console.print(f"{name:>10}: {_pct(sb[key])} -> [bold]{_pct(sa[key])}[/]")
    tokens_b = sb["input_tokens"] + sb["output_tokens"]
    tokens_a = sa["input_tokens"] + sa["output_tokens"]
    console.print(f"{'tokens':>10}: {tokens_b:,} -> {tokens_a:,}")
    console.print("[dim]better/WORSE: a clear flip, every attempt on both sides. "
                  "better?/worse?: the question wobbles, so this can be luck.[/]")
    console.print("[dim]A pass rate that moved is only a change if it moved more than between two runs where nothing changed.[/]")


def cmd_grade(args: argparse.Namespace) -> None:
    keys = {q["id"]: q["grading"] for q in evaluate.load_questions(args.questions)}
    run = evaluate.load_run(args.run)
    if "results" not in run:  # an `eval run` file: graded by code already, no verdicts of yours in it
        raise SystemExit("This is an `eval run` file, with no verdicts of yours to compare with. "
                         "Pass the run you judged by hand in exercise 1: ../exercise1/runs/<run>.json")
    if not any(item.get("verdict") for item in run["results"]):
        raise SystemExit("You haven't judged this run yet. In ../exercise1, run: uv run frituur judge")
    table = Table("question", "you", "grader", "grader's reason")
    # A grader is a classifier, and it can be wrong in two ways that cost different things.
    counts = {"agree": 0, "false pass": 0, "false fail": 0}
    for item in run["results"]:
        if item["id"] not in keys:
            continue
        # The same rules as `eval run`: a crash is a fail or an error, not something to grade.
        outcome, reason = evaluate.outcome_of(keys[item["id"]], item["answer"], item.get("error"))
        if outcome == "error":  # not the agent's fault, so nothing to compare
            table.add_row(item["id"], item.get("verdict", "-"), "[yellow]error[/]", _short(reason, 60))
            continue
        grader = "right" if outcome == "pass" else "wrong"
        you = item.get("verdict", "-")
        if you == grader:
            counts["agree"] += 1
        elif you != "-":
            counts["false pass" if grader == "right" else "false fail"] += 1
        style = "" if you in ("-", grader) else "[bold red]"
        table.add_row(item["id"], you, f"{style}{grader}", _short(reason, 60))
    console.print(table)
    console.print(f"The graders agree with you on [bold]{counts['agree']}[/] answers.")
    console.print(f"  [bold]{counts['false pass']}[/] false pass: you said wrong, the grader let it through. "
                  "This is the dangerous one: a broken answer that looks green.")
    console.print(f"  [bold]{counts['false fail']}[/] false fail: you said right, the grader failed it. "
                  "Annoying, and it hides real progress.")
    if counts["false pass"] + counts["false fail"]:
        console.print("Turn every disagreement into a test in [bold]tests/test_graders.py[/], then: uv run pytest")


def cmd_sql(args: argparse.Namespace) -> None:
    con = sqlite3.connect(f"file:{config.DB_PATH}?mode=ro", uri=True)
    try:
        cursor = con.execute(args.query)
    except sqlite3.Error as exc:
        raise SystemExit(f"SQL error: {exc}")
    table = Table(*[c[0] for c in cursor.description or []])
    for row in cursor.fetchmany(args.limit):
        table.add_row(*(str(v) for v in row))
    console.print(table)


def main() -> None:
    parser = argparse.ArgumentParser(prog="eval", description="Evaluate the frituur agent.")
    sub = parser.add_subparsers(required=True)
    questions = str(config.QUESTIONS_PATH)

    run = sub.add_parser("run", help="Ask every question a few times and grade the answers with code.")
    run.add_argument("--label", default="eval", help="A short name, e.g. baseline or friendlier-prompt.")
    run.add_argument("--repeats", type=int, default=1, help="How often to ask every question.")
    run.add_argument("--questions", default=questions)
    run.add_argument("--only", nargs="*", help="Only these question ids, e.g. --only q01 q07")
    run.add_argument("--parallel", type=int, default=8)
    run.set_defaults(func=cmd_run)

    compare = sub.add_parser("compare", help="Compare two eval runs (default: the last two).")
    compare.add_argument("before", nargs="?")
    compare.add_argument("after", nargs="?")
    compare.set_defaults(func=cmd_compare)

    grade_cmd = sub.add_parser("grade", help="Grade a run you judged by hand, and compare with your verdicts.")
    grade_cmd.add_argument("run", help="A run file from exercise 1, e.g. ../exercise1/runs/<run>.json")
    grade_cmd.add_argument("--questions", default=questions)
    grade_cmd.set_defaults(func=cmd_grade)

    sql = sub.add_parser("sql", help="Run a read-only SQL query on the frituur database.")
    sql.add_argument("query")
    sql.add_argument("--limit", type=int, default=50)
    sql.set_defaults(func=cmd_sql)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
