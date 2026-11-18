"""Command line for evaluating the agent.

    uv run eval run --label baseline --repeats 3   # ask, grade with code, report
    uv run eval compare                            # the last two eval runs side by side
    uv run eval detect                             # run the detectors again on the latest run
    uv run eval grade ../exercise1/runs/<run>.json # do the graders agree with you?
    uv run eval sql "SELECT ..."                   # look up an answer for a new question
    uv run eval log                                # read the production log, note what went wrong
    uv run eval gate --repeats 3                   # for CI: exit 1 unless the gate is green
"""

import argparse
import json
import sqlite3
from pathlib import Path

from rich.console import Console
from rich.table import Table

from eval import evaluate, stats
from eval.graders import grade
from frituur import config, tracing

console = Console()
OUTCOME_MARK = {"pass": "[green]✓[/]", "fail": "[red]✗[/]", "error": "[yellow]![/]"}


def _short(text: str, limit: int) -> str:
    text = text.replace("\n", " ")
    return text if len(text) <= limit else f"{text[:limit]}..."


def _pct(x: float | None) -> str:
    return "-" if x is None else f"{x:.0%}"


def _range(rows: list[dict]) -> str:
    r = stats.pass_rate_range(rows)
    return "" if r is None else f" (95% range {r[0]:.0%}-{r[1]:.0%})"


CHANGE_MARK = {
    "better": "[green]better[/]",
    "worse": "[red]WORSE[/]",
    "better?": "[dim green]better? (wobbles)[/]",
    "worse?": "[dim red]worse? (wobbles)[/]",
    "": "",
}


def _detectors_of(run: dict, qid: str) -> str:
    """Which detectors fired on this question, and on how many attempts."""
    counts: dict[str, int] = {}
    for a in run["attempts"]:
        if a["id"] == qid:
            for name in a.get("detectors", []):
                counts[name] = counts.get(name, 0) + 1
    return ", ".join(f"{name} ×{n}" for name, n in sorted(counts.items()))


def _print_detectors(before: dict | None, after: dict) -> None:
    """Detector counts over the whole run: trace-level evidence that a fix worked."""
    names = sorted(set(after.get("detectors", {})) | set((before or {}).get("detectors", {})))
    if not names:
        return
    if before is None:
        console.print("Detectors: " + ", ".join(f"{n} {after['detectors'].get(n, 0)}" for n in names))
    else:
        console.print("detectors: " + ", ".join(
            f"{n} {before.get('detectors', {}).get(n, 0)} -> {after.get('detectors', {}).get(n, 0)}" for n in names))


def _print_run(run: dict) -> None:
    suites = run.get("suites", {})
    table = Table("question", "suite", "attempts", "passed", "why it failed (first reason)", "detectors")
    for qid, row in evaluate.per_question(run).items():
        marks = "".join(OUTCOME_MARK[o] for o in row["outcomes"])
        passed = f"{row['passes']}/{row['graded']}" if row["graded"] else "-"
        reason = _short(row["reasons"][0], 50) if row["reasons"] else ""
        table.add_row(qid, suites.get(qid, ""), marks, passed, reason, _detectors_of(run, qid))
    console.print(table)
    s, k = run["summary"], run["repeats"]
    rows = evaluate.per_question(run)
    for suite, sc in s.get("by_suite", {}).items():
        in_suite = [row for qid, row in rows.items() if suites.get(qid) == suite]
        console.print(f"{suite:>8}: pass rate {_pct(sc['pass_rate'])}{_range(in_suite)}   pass^{k} {_pct(sc['pass_hat_k'])}")
    flaky = [qid for qid, row in rows.items() if stats.flaky(row)]
    console.print(
        f"Pass rate [bold]{_pct(s['pass_rate'])}[/]{_range(list(rows.values()))}   pass@{k} {_pct(s['pass_at_k'])}   "
        f"pass^{k} {_pct(s['pass_hat_k'])}   errors {s['errors']}   "
        f"{s['input_tokens']:,} in + {s['output_tokens']:,} out tokens   {s['seconds']}s"
    )
    if flaky:
        console.print(f"Flaky (passed and failed in this run): {', '.join(flaky)}")
    _print_detectors(None, s)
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
    broken_gate, wobbly_gate = [], []
    for qid in sorted(set(rows_b) | set(rows_a)):
        b, a = rows_b.get(qid), rows_a.get(qid)
        change = stats.question_change(b, a)
        mark = CHANGE_MARK[change]
        if suites.get(qid) == "gate" and change == "worse":
            mark = "[bold red]GATE BROKEN[/]"
            broken_gate.append(qid)
        elif suites.get(qid) == "gate" and change == "worse?":
            mark = "[bold yellow]gate wobbles[/]"
            wobbly_gate.append(qid)
        table.add_row(qid, suites.get(qid, ""), cell(b), cell(a), mark)
    console.print(table)
    sb, sa = before["summary"], after["summary"]
    for name, key in [("pass rate", "pass_rate"), ("pass@k", "pass_at_k"), ("pass^k", "pass_hat_k")]:
        console.print(f"{name:>10}: {_pct(sb[key])} -> [bold]{_pct(sa[key])}[/]")
    for suite in sorted(set(sb.get("by_suite", {})) & set(sa.get("by_suite", {}))):
        rate_b, rate_a = sb["by_suite"][suite]["pass_rate"], sa["by_suite"][suite]["pass_rate"]
        console.print(f"{suite:>10}: {_pct(rate_b)} -> [bold]{_pct(rate_a)}[/]")
    _print_difference(rows_b, rows_a)
    _print_detectors(sb, sa)
    if broken_gate:
        console.print(f"[bold red]The gate broke on {', '.join(broken_gate)}: this change made something worse that worked.[/]")
    if wobbly_gate:
        console.print(f"[yellow]The gate wobbles on {', '.join(wobbly_gate)}: it failed some attempts. That can be luck "
                      f"or a real regression. Find out: uv run eval run --label check --only {' '.join(wobbly_gate)} --repeats 5[/]")
    tokens_b = sb["input_tokens"] + sb["output_tokens"]
    tokens_a = sa["input_tokens"] + sa["output_tokens"]
    console.print(f"{'tokens':>10}: {tokens_b:,} -> {tokens_a:,}")
    console.print("[dim]better/WORSE: a clear flip, every attempt on both sides. "
                  "better?/worse?: the question wobbles, so this can be luck.[/]")


def _print_difference(rows_b: dict, rows_a: dict) -> None:
    """Is the difference in pass rate more than noise?"""
    d = stats.difference_range(rows_b, rows_a)
    if d is None:
        return
    diff, low, high = d
    console.print(f"{'difference':>10}: [bold]{diff:+.0%}[/] (95% range {low:+.0%} to {high:+.0%}): {stats.verdict(d)}")


def cmd_grade(args: argparse.Namespace) -> None:
    keys = {q["id"]: q["grading"] for q in evaluate.load_questions(args.questions)}
    run = evaluate.load_run(args.run)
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
    console.print(f"The graders agree with you on [bold]{counts['agree']}[/] answers, "
                  f"[bold]{counts['false pass']}[/] false pass (you: wrong, grader: right), "
                  f"[bold]{counts['false fail']}[/] false fail (you: right, grader: wrong).")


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


def cmd_judge_check(args: argparse.Namespace) -> None:
    """Grade replies you labelled by hand with the code grader and the LLM judge, and count agreement.

    A grader is a classifier, so report it like one: how many good replies it passes, how
    many bad replies it fails, on the dev replies and on the test replies separately. And a
    judge is a model: ask it more than once, and see whether it agrees with itself."""
    import yaml
    from rich.markup import escape

    from eval.judge import JUDGE_MODEL

    question = next(q for q in evaluate.load_questions(args.questions) if q["id"] == args.question)
    labelled = yaml.safe_load(Path(args.replies).read_text())
    if args.split != "all":
        labelled = [item for item in labelled if item.get("split", "dev") == args.split]
    console.print(f"Judge: [bold]{JUDGE_MODEL}[/]   agent: {config.MODEL}   "
                  f"{len(labelled)} replies ({args.split}), the judge asked {args.repeats}x each")
    table = Table("split", "reply", "you", "code grader", "LLM judge", "judge's reason")
    results = []  # (split, human, code, judge, stable)
    for item in labelled:
        code = "pass" if grade(question["code_grading"], item["reply"]).passed else "fail"
        verdicts = [grade(question["grading"], item["reply"]) for _ in range(args.repeats)]
        votes = [v.passed for v in verdicts]
        judge = "pass" if sum(votes) > len(votes) / 2 else "fail"  # majority; a tie is a fail
        stable = len(set(votes)) == 1
        results.append((item.get("split", "dev"), item["human"], code, judge, stable))

        def mark(v: str) -> str:
            return v if v == item["human"] else f"[bold red]{v}[/]"

        judged = mark(judge) + ("" if stable else f" [yellow]({sum(votes)}/{len(votes)} pass)[/]")
        table.add_row(item.get("split", "dev"), escape(_short(item["reply"], 40)), item["human"], mark(code),
                      judged, escape(_short(verdicts[0].reason, 45)))
    console.print(table)
    for split in sorted({r[0] for r in results}):
        rows = [r for r in results if r[0] == split]
        good = [r for r in rows if r[1] == "pass"]
        bad = [r for r in rows if r[1] == "fail"]
        console.rule(f"{split} ({len(rows)} replies: {len(good)} good, {len(bad)} bad)")
        for name, col in [("code grader", 2), ("LLM judge", 3)]:
            agree = sum(r[col] == r[1] for r in rows)
            passes_good = sum(r[col] == "pass" for r in good)
            fails_bad = sum(r[col] == "fail" for r in bad)
            console.print(f"{name:>12}: agrees on [bold]{agree}/{len(rows)}[/]   "
                          f"passes good replies {passes_good}/{len(good)}   fails bad replies {fails_bad}/{len(bad)}")
    unstable = sum(not r[4] for r in results)
    if args.repeats > 1:
        console.print(f"The judge changed its mind on [bold]{unstable}[/] of {len(results)} replies.")
    test = [r for r in results if r[0] == "test"]
    if test:
        agreement = sum(r[3] == r[1] for r in test) / len(test)
        fit = agreement >= MIN_JUDGE_AGREEMENT and (args.repeats == 1 or unstable == 0)
        verdict = "[green]fit to grade on its own[/]" if fit else "[red]not fit to grade on its own yet[/]"
        console.print(f"On the test replies the judge agrees with you on {agreement:.0%} "
                      f"(the bar: {MIN_JUDGE_AGREEMENT:.0%}, and stable when asked again): {verdict}.")
        if args.repeats == 1:
            console.print("[dim]Add --repeats 3 to check whether the judge agrees with itself.[/]")


# Below this agreement with your labels on the test replies, the judge can't gate anything.
MIN_JUDGE_AGREEMENT = 0.8


def cmd_log(args: argparse.Namespace) -> None:
    """Read the production log one answer at a time, and write down the first thing that went wrong."""
    import yaml
    from rich.markup import escape
    from rich.panel import Panel
    from rich.prompt import Prompt

    log = yaml.safe_load(Path(args.log).read_text())
    notes_path = Path(args.notes)
    notes = (yaml.safe_load(notes_path.read_text()) if notes_path.exists() else None) or {}
    console.print(f"{len(log)} answers from the first week of real use. For each one, write down only the "
                  "[bold]first[/] thing that went wrong, in your own words. Enter if nothing went wrong, q to stop. "
                  f"Your notes are saved in {notes_path.name} as you go.")
    for i, entry in enumerate(log, 1):
        if entry["id"] in notes and not args.again:
            continue
        console.rule(f"{entry['id']}  ({i}/{len(log)})  {entry['when']}  asked by {entry['asked_by']}")
        console.print(f"[bold]Question:[/] {escape(entry['question'])}")
        for call in entry.get("tools") or ["(no tool calls)"]:
            console.print(f"  [cyan]{escape(call)}[/]")
        console.print(Panel(escape(entry["answer"].strip()), title="Agent", border_style="cyan"))
        feedback = entry.get("feedback", "none")
        style = {"up": "green", "down": "red"}.get(feedback, "dim")
        comment = f": {escape(entry['comment'])}" if entry.get("comment") else ""
        console.print(f"[{style}]Feedback: {feedback}{comment}[/]")
        note = Prompt.ask("First thing that went wrong", default="", show_default=False)
        if note.strip().lower() == "q":
            break
        notes[entry["id"]] = note.strip() or "ok"
        notes_path.write_text(yaml.safe_dump(notes, sort_keys=False, allow_unicode=True))
    wrong = {pid: note for pid, note in notes.items() if note != "ok"}
    console.rule("Your notes")
    for pid, note in wrong.items():
        console.print(f"{pid}  {note}")
    console.print(f"{len(wrong)} of {len(notes)} answers had something wrong. Now group the notes that mean the "
                  "same thing, name every group, and count them in results.md.")


def cmd_detect(args: argparse.Namespace) -> None:
    """Run the detectors again on a saved run: no model calls, so you can try a new detector in seconds."""
    from eval.detectors import detect

    path = Path(args.run) if args.run else evaluate.latest_eval()
    run = evaluate.load_run(path)
    for a in run["attempts"]:
        a["detectors"] = detect(a["steps"], a["answer"])
    run["summary"] = evaluate.summarise(run)
    path.write_text(json.dumps(run, indent=2, ensure_ascii=False))
    console.print(f"Detectors run again on [bold]{path.name}[/]")
    _print_run(run)


def cmd_gate(args: argparse.Namespace) -> None:
    """For CI: run the gate and exit with code 1 unless it's green, so a pipeline can stop a merge."""
    questions = [q for q in evaluate.load_questions(args.questions) if q.get("suite", "hill") in args.suite]
    if not questions:
        raise SystemExit(f"No questions in suite(s) {', '.join(args.suite)}.")
    console.print(f"Gate: {len(questions)} questions x {args.repeats}, every question must pass "
                  f"at least {args.min_rate:.0%} of its attempts.")
    run = evaluate.run_eval(questions, args.label, args.repeats, args.parallel)
    _print_run(run)
    rows = evaluate.per_question(run)
    # A question with only errors couldn't be checked, and an unchecked gate is not a green gate.
    red = [qid for qid, row in rows.items() if row["rate"] is None or row["rate"] < args.min_rate]
    if red:
        console.print(f"[bold red]GATE RED on {', '.join(red)}.[/] Saved to {Path(run['path']).name}")
        raise SystemExit(1)
    console.print(f"[bold green]Gate green.[/] Saved to {Path(run['path']).name}")


def main() -> None:
    parser = argparse.ArgumentParser(prog="eval", description="Evaluate the frituur agent.")
    sub = parser.add_subparsers(required=True)
    questions = str(config.QUESTIONS_PATH)

    run = sub.add_parser("run", help="Ask every question a few times and grade the answers with code.")
    run.add_argument("--label", default="eval", help="A short name, e.g. baseline or friendlier-prompt.")
    run.add_argument("--repeats", type=int, default=1, help="How often to ask every question.")
    run.add_argument("--questions", default=questions)
    run.add_argument("--only", nargs="*", help="Only these question ids, e.g. --only q01 q07")
    run.add_argument("--suite", choices=["hill", "gate", "heldout"], help="Only the questions of one suite.")
    run.add_argument("--parallel", type=int, default=8)
    run.set_defaults(func=cmd_run)

    compare = sub.add_parser("compare", help="Compare two eval runs (default: the latest with the one before it on the same questions).")
    compare.add_argument("before", nargs="?")
    compare.add_argument("after", nargs="?")
    compare.set_defaults(func=cmd_compare)

    detect = sub.add_parser("detect", help="Run the detectors again on a saved run, without the model.")
    detect.add_argument("run", nargs="?", help="A run file (default: the latest eval run).")
    detect.set_defaults(func=cmd_detect)

    gate = sub.add_parser("gate", help="For CI: run the gate suite, exit with code 1 unless it's green.")
    gate.add_argument("--suite", nargs="+", default=["gate"], help="The suite(s) that must stay green.")
    gate.add_argument("--repeats", type=int, default=3)
    gate.add_argument("--min-rate", type=float, default=1.0,
                      help="The share of attempts every question must pass (1.0: all of them).")
    gate.add_argument("--label", default="gate")
    gate.add_argument("--questions", default=questions)
    gate.add_argument("--parallel", type=int, default=8)
    gate.set_defaults(func=cmd_gate)

    grade_cmd = sub.add_parser("grade", help="Grade a run you judged by hand, and compare with your verdicts.")
    grade_cmd.add_argument("run", help="A run file from exercise 1, e.g. ../exercise1/runs/<run>.json")
    grade_cmd.add_argument("--questions", default=questions)
    grade_cmd.set_defaults(func=cmd_grade)

    jc = sub.add_parser("judge-check", help="Check a grader against replies you labelled by hand.")
    jc.add_argument("--questions", default=str(config.LAB_DIR / "questions_bonus.yaml"))
    jc.add_argument("--question", default="b01")
    jc.add_argument("--replies", default=str(config.LAB_DIR / "judge_check.yaml"))
    jc.add_argument("--split", choices=["dev", "test", "all"], default="dev",
                    help="Which labelled replies: tune on dev, measure on test once at the end.")
    jc.add_argument("--repeats", type=int, default=1, help="Ask the judge this many times per reply.")
    jc.set_defaults(func=cmd_judge_check)

    log = sub.add_parser("log", help="Read the production log and note the first thing that went wrong in every answer.")
    log.add_argument("--log", default=str(config.LAB_DIR / "production_log.yaml"))
    log.add_argument("--notes", default=str(config.LAB_DIR / "log_notes.yaml"))
    log.add_argument("--again", action="store_true", help="Also show answers you already wrote a note for.")
    log.set_defaults(func=cmd_log)

    sql = sub.add_parser("sql", help="Run a read-only SQL query on the frituur database.")
    sql.add_argument("query")
    sql.add_argument("--limit", type=int, default=50)
    sql.set_defaults(func=cmd_sql)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
