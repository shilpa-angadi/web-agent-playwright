"""Run the agent over the task set in a real browser; score task success.

Everything runs in-process: the site is rendered to a temp dir, served on
localhost, and driven with a headless Chromium. A task succeeds when the agent's
returned value equals the gold answer exactly.
"""

from __future__ import annotations

import tempfile
from dataclasses import dataclass

from webagent.agent import BrowserAgent
from webagent.model import Result, Task
from webagent.server import serve_site
from webagent.site import build_site
from webagent.tasks import eval_tasks


@dataclass(frozen=True)
class TaskOutcome:
    goal: str
    success: bool
    got: object
    expected: object


@dataclass(frozen=True)
class EvalReport:
    outcomes: tuple[TaskOutcome, ...]

    @property
    def n(self) -> int:
        return len(self.outcomes)

    @property
    def n_success(self) -> int:
        return sum(o.success for o in self.outcomes)

    @property
    def success_rate(self) -> float:
        return self.n_success / self.n if self.n else 0.0


def matches(result: Result, task: Task) -> bool:
    return result.value == task.expected


def run_eval(*, headless: bool = True) -> EvalReport:
    from playwright.sync_api import sync_playwright

    outcomes: list[TaskOutcome] = []
    with tempfile.TemporaryDirectory() as tmp:
        build_site(tmp)
        with serve_site(tmp) as base, sync_playwright() as pw:
            browser = pw.chromium.launch(headless=headless)
            page = browser.new_page()
            agent = BrowserAgent(page)
            for task in eval_tasks():
                try:
                    result = agent.run(base, task)
                    ok = matches(result, task)
                    got = result.value
                except Exception as exc:  # a crash is a failed task, not a crashed eval
                    ok = False
                    got = f"error: {exc}"
                outcomes.append(TaskOutcome(task.goal, ok, got, task.expected))
            browser.close()
    return EvalReport(outcomes=tuple(outcomes))
