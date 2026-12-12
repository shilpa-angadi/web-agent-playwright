"""Command line: run the task eval, or serve the demo site to look at it."""

from __future__ import annotations

import sys
import tempfile
import time

import typer

from webagent.evaluate import run_eval
from webagent.gate import check_gate
from webagent.server import serve_site
from webagent.site import build_site

app = typer.Typer(add_completion=False, help="A keyless Playwright browser agent over a bundled site.")


@app.callback()
def main() -> None:
    """Rule-driven browser agent + task eval."""


@app.command()
def eval(check: bool = False, headed: bool = False) -> None:
    """Run the agent over every task in a headless browser and score success."""
    report = run_eval(headless=not headed)
    for o in report.outcomes:
        mark = "ok  " if o.success else "FAIL"
        typer.echo(f"[{mark}] {o.goal}")
        if not o.success:
            typer.echo(f"        got {o.got!r} expected {o.expected!r}")
    typer.echo(f"\nsuccess {report.success_rate:.3f} ({report.n_success}/{report.n})")
    if check:
        gate = check_gate(report)
        typer.echo(f"GATE: {'PASS' if gate.passed else 'FAIL'} — {gate.reason}")
        if not gate.passed:
            sys.exit(1)


@app.command()
def serve(seconds: int = 60) -> None:
    """Build and serve the demo site locally for a while (to inspect by hand)."""
    with tempfile.TemporaryDirectory() as tmp:
        build_site(tmp)
        with serve_site(tmp) as base:
            typer.echo(f"serving demo site at {base} for {seconds}s (catalog.html, contact.html)")
            time.sleep(seconds)


if __name__ == "__main__":
    app()
