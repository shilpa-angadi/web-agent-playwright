"""Task and result types for the browser agent."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

TaskKind = Literal["find_price", "count_category", "products_over", "submit_contact"]


@dataclass(frozen=True)
class Task:
    kind: TaskKind
    goal: str
    params: dict[str, str | float]
    expected: object  # float | int | tuple[str, ...] | str


@dataclass(frozen=True)
class Result:
    ok: bool
    value: object
    detail: str = ""
