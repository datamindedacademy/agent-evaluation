"""Command line for the lab.

    uv run frituur ask "How much does a large portion of fries cost?"
    uv run frituur run --label baseline          # ask all questions, save the answers
    uv run frituur judge                         # mark the latest run by hand
    uv run frituur runs                          # list runs and their scores
"""

import argparse
import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

import yaml
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

from frituur import config, tracing
from frituur.agent import Step, run_agent

console = Console()
DEFAULT_QUESTIONS = config.QUESTIONS_PATH


def _short(text: str, limit: int = 300) -> str:
    text = text.replace("\n", " ")
    return text if len(text) <= limit else f"{text[:limit]}... ({len(text):,} characters)"


def _print_step(step: Step) -> None:
    console.print(f"  [cyan]→ {step.tool}[/]({json.dumps(step.arguments)})")
    console.print(f"    [dim]{_short(step.result)}[/]")


def _start_tracing() -> None:
    if tracing.setup():
        console.print(f"[dim]Tracing to Phoenix at {config.PHOENIX_URL}[/]")
    elif config.TRACING:
        console.print("[dim]Phoenix is not running, so no traces. Start it with: uv run phoenix serve[/]")


def cmd_ask(args: argparse.Namespace) -> None:
    _start_tracing()
    console.print(f"[bold]Q:[/] {args.question}  [dim]({config.MODEL})[/]")
    result = run_agent(args.question, metadata={"run_label": "ask"})
    tracing.flush()
    for step in result.steps:
        _print_step(step)
    if result.error:
        console.print(f"[red]ERROR:[/] {result.error}")
        return
    console.print(Panel(Markdown(result.answer or "(empty answer)"), title="Answer", border_style="green"))
    console.print(
        f"[dim]{len(result.steps)} tool calls, {result.seconds}s, "
        f"{result.input_tokens:,} input + {result.output_tokens:,} output tokens[/]"
    )
    if result.trace_id:
        console.print(f"[dim]Trace: {tracing.trace_url(result.trace_id)}[/]")


def cmd_run(args: argparse.Namespace) -> None:
    questions = yaml.safe_load(Path(args.questions).read_text())
    if args.only:
        questions = [q for q in questions if q["id"] in args.only]
    started = datetime.now()
    run_id = f"{started:%Y%m%d-%H%M%S}-{args.label}"
    _start_tracing()
    console.print(f"Asking {len(questions)} questions to [bold]{config.MODEL}[/]...")
    results = {}
    with ThreadPoolExecutor(max_workers=args.parallel) as pool:
        futures = {
            pool.submit(
                run_agent,
                q["question"],
                metadata={"run_label": args.label, "question_id": q["id"]},
                session_id=run_id,
            ): q
            for q in questions
        }
        for future in as_completed(futures):
            q = futures[future]
            result = future.result()
            results[q["id"]] = {"id": q["id"], "reference": q["answer"], **asdict(result)}
            status = "[red]error[/]" if result.error else f"{len(result.steps)} tool calls, {result.seconds}s"
            console.print(f"  {q['id']} done ({status})")
    tracing.flush()
    traced = any(r["trace_id"] for r in results.values())
    run = {
        "label": args.label,
        "phoenix_session": tracing.session_url(run_id) if traced else None,
        "model": config.MODEL,
        "provider": config.PROVIDER,
        "started_at": started.isoformat(timespec="seconds"),
        "run_seconds": round((datetime.now() - started).total_seconds(), 1),
        "questions_file": str(Path(args.questions)),
        "results": [results[q["id"]] for q in questions],
    }
    config.RUNS_DIR.mkdir(exist_ok=True)
    path = config.RUNS_DIR / f"{run_id}.json"
    path.write_text(json.dumps(run, indent=2, ensure_ascii=False))
    console.print(f"Saved to [bold]{path.relative_to(config.LAB_DIR)}[/] ({run['run_seconds']}s). "
                  f"Now mark it: [bold]uv run frituur judge[/]")
    if traced:
        console.print(f"All traces of this run: {run['phoenix_session']}")


def _latest_run() -> Path:
    runs = sorted(config.RUNS_DIR.glob("*.json"))
    if not runs:
        raise SystemExit("No runs yet. Start with: uv run frituur run --label baseline")
    return runs[-1]


def _show_trace(item: dict) -> None:
    if not item["steps"]:
        console.print("  [dim](no tool calls)[/]")
    for step in item["steps"]:
        _print_step(Step(**step))
    if item.get("trace_id"):
        console.print(f"  [dim]Full trace in Phoenix: {tracing.trace_url(item['trace_id'])}[/]")


def cmd_judge(args: argparse.Namespace) -> None:
    path = Path(args.run) if args.run else _latest_run()
    run = json.loads(path.read_text())
    items = run["results"]
    console.print(f"Judging [bold]{path.name}[/]: {len(items)} answers. "
                  "Type [bold]y[/] (right), [bold]n[/] (wrong), [bold]t[/] (show the tool calls), [bold]q[/] (stop).")
    started = time.perf_counter()
    for i, item in enumerate(items, 1):
        if item.get("verdict") and not args.again:
            continue
        console.rule(f"{item['id']}  ({i}/{len(items)})")
        console.print(f"[bold]Question:[/] {item['question']}")
        if item.get("error"):
            console.print(f"[red]The agent crashed:[/] {item['error']}")
        else:
            console.print(Panel(Markdown(item["answer"] or "(empty answer)"), title="Agent", border_style="cyan"))
        console.print(Panel(item["reference"], title="Answer key", border_style="green"))
        while True:
            choice = Prompt.ask("Right?", choices=["y", "n", "t", "q"])
            if choice == "t":
                _show_trace(item)
                continue
            break
        if choice == "q":
            break
        item["verdict"] = "right" if choice == "y" else "wrong"
        note = Prompt.ask("Note (optional, Enter to skip)", default="")
        if note:
            item["note"] = note
    seconds = round(time.perf_counter() - started)
    run["judge_seconds"] = run.get("judge_seconds", 0) + seconds
    path.write_text(json.dumps(run, indent=2, ensure_ascii=False))
    _summary(run)


def _summary(run: dict) -> None:
    items = run["results"]
    judged = [i for i in items if i.get("verdict")]
    right = sum(i["verdict"] == "right" for i in judged)
    judge_min, judge_sec = divmod(run.get("judge_seconds", 0), 60)
    console.rule("Result")
    console.print(f"Score: [bold]{right}/{len(judged)}[/] judged right ({len(items) - len(judged)} not judged yet)")
    console.print(f"Running the agent took {run['run_seconds']}s; judging it by hand took {judge_min}m{judge_sec:02d}s.")
    console.print("Write both numbers in results.md.")


def cmd_runs(args: argparse.Namespace) -> None:
    table = Table("run", "model", "judged right", "run time", "judge time")
    for path in sorted(config.RUNS_DIR.glob("*.json")):
        run = json.loads(path.read_text())
        judged = [i for i in run["results"] if i.get("verdict")]
        right = sum(i["verdict"] == "right" for i in judged)
        table.add_row(path.stem, run["model"], f"{right}/{len(judged)}" if judged else "-",
                      f"{run['run_seconds']}s", f"{run.get('judge_seconds', 0)}s")
    console.print(table)


def main() -> None:
    parser = argparse.ArgumentParser(prog="frituur", description="The frituur agent lab.")
    sub = parser.add_subparsers(required=True)

    ask = sub.add_parser("ask", help="Ask the agent one question and watch its tool calls.")
    ask.add_argument("question")
    ask.set_defaults(func=cmd_ask)

    run = sub.add_parser("run", help="Ask every question in a questions file and save the answers.")
    run.add_argument("--label", default="run", help="A short name for this run, e.g. baseline or friendlier-prompt.")
    run.add_argument("--questions", default=str(DEFAULT_QUESTIONS))
    run.add_argument("--only", nargs="*", help="Only these question ids, e.g. --only q01 q07")
    run.add_argument("--parallel", type=int, default=5)
    run.set_defaults(func=cmd_run)

    judge = sub.add_parser("judge", help="Mark the answers of a run as right or wrong, by hand.")
    judge.add_argument("run", nargs="?", help="Path to a run file (default: the latest run).")
    judge.add_argument("--again", action="store_true", help="Judge answers that already have a verdict too.")
    judge.set_defaults(func=cmd_judge)

    runs = sub.add_parser("runs", help="List all runs with their scores.")
    runs.set_defaults(func=cmd_runs)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
