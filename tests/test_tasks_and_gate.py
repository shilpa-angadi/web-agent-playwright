"""Gold task answers and the gate (no browser needed)."""

from __future__ import annotations

from webagent.evaluate import EvalReport, TaskOutcome
from webagent.gate import check_gate
from webagent.tasks import eval_tasks


def test_gold_answers_are_correct() -> None:
    tasks = eval_tasks()
    price = next(t for t in tasks if t.kind == "find_price" and t.params["name"] == "Alpine Down Jacket")
    assert price.expected == 220.00

    bags = next(t for t in tasks if t.kind == "count_category" and t.params["category"] == "Bags")
    assert bags.expected == 3

    over100 = next(t for t in tasks if t.kind == "products_over" and t.params["price"] == 100.0)
    assert "Alpine Down Jacket" in over100.expected  # type: ignore[operator]
    assert len(over100.expected) == 4  # type: ignore[arg-type]

    missing = next(t for t in tasks if t.params.get("name") == "Nonexistent Item")
    assert missing.expected is None


def _report(successes: list[bool]) -> EvalReport:
    return EvalReport(tuple(TaskOutcome(f"t{i}", s, None, None) for i, s in enumerate(successes)))


def test_gate_requires_every_task() -> None:
    assert check_gate(_report([True, True, True])).passed
    failing = check_gate(_report([True, False, True]))
    assert not failing.passed
    assert "failed" in failing.reason
