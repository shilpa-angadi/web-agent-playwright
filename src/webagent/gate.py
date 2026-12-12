"""The eval gate: every browser task must succeed.

This is a functional correctness gate (like end-to-end tests), not a noisy
accuracy metric — a deterministic agent on a known site either completes a task
or has a bug. The floor is therefore a full 1.0 success rate.
"""

from __future__ import annotations

from dataclasses import dataclass

from webagent.evaluate import EvalReport

MIN_SUCCESS_RATE = 1.0


@dataclass(frozen=True)
class GateResult:
    passed: bool
    reason: str


def check_gate(report: EvalReport, *, floor: float = MIN_SUCCESS_RATE) -> GateResult:
    passed = report.success_rate >= floor
    failed = [o.goal for o in report.outcomes if not o.success]
    reason = f"success {report.success_rate:.3f} ({report.n_success}/{report.n})" + (
        "" if passed else " — failed: " + "; ".join(failed)
    )
    return GateResult(passed=passed, reason=reason)
