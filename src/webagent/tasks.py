"""The held-out browser-task set, with gold answers derived from the site data."""

from __future__ import annotations

from webagent.model import Task
from webagent.site import contact_ref
from webagent.site_data import PRODUCTS, by_name, categories, in_category


def eval_tasks() -> tuple[Task, ...]:
    tasks: list[Task] = []

    for name in ("Alpine Down Jacket", "Camp Sandal", "Insulated Bottle", "Summit 60L Pack"):
        product = by_name(name)
        assert product is not None
        tasks.append(Task("find_price", f"the price of {name}", {"name": name}, product.price))

    for cat in categories():
        tasks.append(Task("count_category", f"how many products in {cat}", {"category": cat}, len(in_category(cat))))

    for threshold in (100.0, 50.0):
        names = tuple(sorted(p.name for p in PRODUCTS if p.price > threshold))
        tasks.append(Task("products_over", f"products priced over {threshold:.0f}", {"price": threshold}, names))

    for name, message in (("Dana", "Please send a quote for the Summit pack."), ("Lee", "Hi")):
        tasks.append(
            Task(
                "submit_contact",
                f"submit the contact form as {name}",
                {"name": name, "email": "buyer@example.com", "message": message},
                contact_ref(name, message),
            )
        )

    # Robustness: a product that does not exist. The agent must report "not found"
    # (value None), never invent a price.
    tasks.append(Task("find_price", "the price of a product that does not exist", {"name": "Nonexistent Item"}, None))

    return tuple(tasks)
