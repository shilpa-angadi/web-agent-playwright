"""A rule-driven browser agent: one deterministic action plan per task kind.

There is no model here. Each task kind maps to a fixed sequence of Playwright
actions against the bundled site. The agent returns a typed Result; it raises
nothing on a "not found" — it returns ok=False so the evaluator can score it.
"""

from __future__ import annotations

import re
from typing import TYPE_CHECKING

from webagent.model import Result, Task

if TYPE_CHECKING:
    from playwright.sync_api import Page

_REF = re.compile(r"(CONF-\d+-\d+)")


class BrowserAgent:
    def __init__(self, page: Page) -> None:
        self.page = page

    def run(self, base_url: str, task: Task) -> Result:
        if task.kind == "find_price":
            return self._find_price(base_url, str(task.params["name"]))
        if task.kind == "count_category":
            return self._count_category(base_url, str(task.params["category"]))
        if task.kind == "products_over":
            return self._products_over(base_url, float(task.params["price"]))
        if task.kind == "submit_contact":
            return self._submit_contact(base_url, task)
        return Result(ok=False, value=None, detail=f"unknown task kind {task.kind}")

    def _find_price(self, base: str, name: str) -> Result:
        self.page.goto(f"{base}/catalog.html")
        row = self.page.locator(f'tr.product:has(td.name:text-is("{name}"))')
        if row.count() == 0:
            return Result(ok=False, value=None, detail=f"no product named {name!r}")
        raw = row.locator("td.price").get_attribute("data-price")
        return Result(ok=raw is not None, value=float(raw) if raw else None)

    def _count_category(self, base: str, category: str) -> Result:
        self.page.goto(f"{base}/catalog.html")
        self.page.select_option("#category", category)
        rows = self.page.locator("tr.product")
        visible = sum(rows.nth(i).is_visible() for i in range(rows.count()))
        return Result(ok=True, value=int(visible))

    def _products_over(self, base: str, price: float) -> Result:
        self.page.goto(f"{base}/catalog.html")
        rows = self.page.locator("tr.product")
        names: list[str] = []
        for i in range(rows.count()):
            row = rows.nth(i)
            raw = row.locator("td.price").get_attribute("data-price")
            if raw is not None and float(raw) > price:
                names.append(row.locator("td.name").inner_text())
        return Result(ok=True, value=tuple(sorted(names)))

    def _submit_contact(self, base: str, task: Task) -> Result:
        self.page.goto(f"{base}/contact.html")
        self.page.fill("#name", str(task.params["name"]))
        self.page.fill("#email", str(task.params["email"]))
        self.page.fill("#message", str(task.params["message"]))
        self.page.click("#send")
        self.page.locator("#confirmation").wait_for(state="visible", timeout=5000)
        text = self.page.locator("#confirmation").inner_text()
        m = _REF.search(text)
        if not m:
            return Result(ok=False, value=None, detail=f"no reference in {text!r}")
        return Result(ok=True, value=m.group(1), detail=text)
