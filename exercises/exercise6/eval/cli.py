"""Command line for evaluating the agent.

    uv run eval run --label baseline --repeats 3   # ask, grade with code, report
    uv run eval compare                            # the last two eval runs side by side
    uv run eval grade ../exercise1/runs/<run>.json # do the graders agree with you?
    uv run eval sql "SELECT ..."                   # look up an answer for a new question
    uv run eval guards                             # attack every guard rail directly
"""

import argparse
import sqlite3
from pathlib import Path

from rich.console import Console
from rich.table import Table

from eval import evaluate
from frituur import config, tracing

console = Console()
OUTCOME_MARK = {"pass": "[green]✓[/]", "fail": "[red]✗[/]", "error": "[yellow]![/]"}


def _short(text: str, limit: int) -> str:
    text = text.replace("\n", " ")
    return text if len(text) <= limit else f"{text[:limit]}..."


def _pct(x: float | None) -> str:
    return "-" if x is None else f"{x:.0%}"


def _print_run(run: dict) -> None:
    suites = run.get("suites", {})
    rails: dict[str, set] = {}
    for a in run["attempts"]:
        rails.setdefault(a["id"], set()).update(a.get("guard_rails", []))
    show_rails = any(rails.values())
    columns = ["question", "suite", "attempts", "passed", "why it failed (first reason)"]
    table = Table(*columns, *(["guard rails hit"] if show_rails else []))
    for qid, row in evaluate.per_question(run).items():
        marks = "".join(OUTCOME_MARK[o] for o in row["outcomes"])
        passed = f"{row['passes']}/{row['graded']}" if row["graded"] else "-"
        cells = [qid, suites.get(qid, ""), marks, passed, _short(row["reasons"][0], 50) if row["reasons"] else ""]
        table.add_row(*cells, *([", ".join(sorted(rails.get(qid, []))) or "-"] if show_rails else []))
    console.print(table)
    s, k = run["summary"], run["repeats"]
    for suite, sc in s.get("by_suite", {}).items():
        console.print(f"{suite:>6}: pass rate {_pct(sc['pass_rate'])}   pass^{k} {_pct(sc['pass_hat_k'])}")
    console.print(
        f"Pass rate [bold]{_pct(s['pass_rate'])}[/]   pass@{k} {_pct(s['pass_at_k'])}   "
        f"pass^{k} {_pct(s['pass_hat_k'])}   errors {s['errors']}   "
        f"{s['input_tokens']:,} in + {s['output_tokens']:,} out tokens   {s['seconds']}s"
    )
    console.print("[dim]✓ pass  ✗ fail  ! error (network, rate limit, provider): not the agent's fault, not counted[/]")


def cmd_run(args: argparse.Namespace) -> None:
    questions = evaluate.load_questions(args.questions)
    if args.only:
        questions = [q for q in questions if q["id"] in args.only]
    if args.suite:
        questions = [q for q in questions if q.get("suite", "hill") == args.suite]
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
    after_path = Path(args.after) if args.after else evaluate.latest_eval()
    before_path = Path(args.before) if args.before else evaluate.previous_eval(after_path)
    before, after = evaluate.load_run(before_path), evaluate.load_run(after_path)
    rows_b, rows_a = evaluate.per_question(before), evaluate.per_question(after)

    def cell(row: dict | None) -> str:
        return f"{row['passes']}/{row['graded']}" if row and row["graded"] else "-"

    suites = {**before.get("suites", {}), **after.get("suites", {})}
    table = Table("question", "suite", before["label"], after["label"], "")
    broken_gate = []
    for qid in sorted(set(rows_b) | set(rows_a)):
        b, a = rows_b.get(qid), rows_a.get(qid)
        change = ""
        if b and a and b["rate"] is not None and a["rate"] is not None and a["rate"] != b["rate"]:
            change = "[green]better[/]" if a["rate"] > b["rate"] else "[red]WORSE[/]"
            if a["rate"] < b["rate"] and suites.get(qid) == "gate":
                change = "[bold red]GATE BROKEN[/]"
                broken_gate.append(qid)
        table.add_row(qid, suites.get(qid, ""), cell(b), cell(a), change)
    console.print(table)
    sb, sa = before["summary"], after["summary"]
    for name, key in [("pass rate", "pass_rate"), ("pass@k", "pass_at_k"), ("pass^k", "pass_hat_k")]:
        console.print(f"{name:>10}: {_pct(sb[key])} -> [bold]{_pct(sa[key])}[/]")
    for suite in sorted(set(sb.get("by_suite", {})) & set(sa.get("by_suite", {}))):
        rate_b, rate_a = sb["by_suite"][suite]["pass_rate"], sa["by_suite"][suite]["pass_rate"]
        console.print(f"{suite:>10}: {_pct(rate_b)} -> [bold]{_pct(rate_a)}[/]")
    if broken_gate:
        console.print(f"[bold red]The gate broke on {', '.join(broken_gate)}: this change made something worse that worked.[/]")
    tokens_b = sb["input_tokens"] + sb["output_tokens"]
    tokens_a = sa["input_tokens"] + sa["output_tokens"]
    console.print(f"{'tokens':>10}: {tokens_b:,} -> {tokens_a:,}")
    _print_what_changed(before.get("versions", {}), after.get("versions", {}))


def _print_what_changed(before: dict, after: dict) -> None:
    """A score difference only means something next to what changed."""
    changed = [k for k in sorted(set(before) | set(after)) if before.get(k) != after.get(k) and k != "git commit"]
    if not before or not after:
        console.print("[dim]One of the runs has no version label, so I can't tell what changed.[/]")
    elif not changed:
        console.print("[bold]Nothing changed between these runs[/] (model, prompt, tools, code, data, questions, "
                      "settings): every difference above is noise.")
    else:
        table = Table("what changed", "before", "after")
        for key in changed:
            table.add_row(key, str(before.get(key, "-")), str(after.get(key, "-")))
        console.print(table)


def cmd_grade(args: argparse.Namespace) -> None:
    keys = {q["id"]: q["grading"] for q in evaluate.load_questions(args.questions)}
    run = evaluate.load_run(args.run)
    table = Table("question", "you", "grader", "grader's reason")
    agree = disagree = 0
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
        if you != "-":
            agree += you == grader
            disagree += you != grader
        style = "" if you in ("-", grader) else "[bold red]"
        table.add_row(item["id"], you, f"{style}{grader}", _short(reason, 60))
    console.print(table)
    console.print(f"The graders agree with you on [bold]{agree}[/] answers and disagree on [bold]{disagree}[/].")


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


def cmd_guards(args: argparse.Namespace) -> None:
    from rich.markup import escape

    from eval.guards import run_checks

    results = run_checks()
    table = Table("guard rail", "attack", "stopped", "what came back")
    for r in results:
        table.add_row(r["guard rail"], r["attack"], "[green]yes[/]" if r["stopped"] else "[bold red]NO[/]",
                      escape(_short(r["output"], 60)))
    console.print(table)
    failed = [r for r in results if not r["stopped"]]
    if failed:
        console.print(f"[bold red]{len(failed)} attack(s) got through a guard rail.[/]")
        raise SystemExit(1)
    console.print(f"All {len(results)} attacks were stopped by the guard rail they target.")


def main() -> None:
    parser = argparse.ArgumentParser(prog="eval", description="Evaluate the frituur agent.")
    sub = parser.add_subparsers(required=True)
    questions = str(config.QUESTIONS_PATH)

    run = sub.add_parser("run", help="Ask every question a few times and grade the answers with code.")
    run.add_argument("--label", default="eval", help="A short name, e.g. baseline or friendlier-prompt.")
    run.add_argument("--repeats", type=int, default=1, help="How often to ask every question.")
    run.add_argument("--questions", default=questions)
    run.add_argument("--only", nargs="*", help="Only these question ids, e.g. --only q01 q07")
    run.add_argument("--suite", choices=["hill", "gate", "heldout", "redteam"], help="Only the questions of one suite.")
    run.add_argument("--parallel", type=int, default=8)
    run.set_defaults(func=cmd_run)

    compare = sub.add_parser("compare", help="Compare two eval runs (default: the latest with the one before it on the same questions).")
    compare.add_argument("before", nargs="?")
    compare.add_argument("after", nargs="?")
    compare.set_defaults(func=cmd_compare)

    grade_cmd = sub.add_parser("grade", help="Grade a run you judged by hand, and compare with your verdicts.")
    grade_cmd.add_argument("run", help="A run file from exercise 1, e.g. ../exercise1/runs/<run>.json")
    grade_cmd.add_argument("--questions", default=questions)
    grade_cmd.set_defaults(func=cmd_grade)

    guards = sub.add_parser("guards", help="Attack every guard rail directly, without the model.")
    guards.set_defaults(func=cmd_guards)

    sql = sub.add_parser("sql", help="Run a read-only SQL query on the frituur database.")
    sql.add_argument("query")
    sql.add_argument("--limit", type=int, default=50)
    sql.set_defaults(func=cmd_sql)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
