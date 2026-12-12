"""The data behind the bundled demo site. Gold answers derive from this list."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    pid: int
    name: str
    category: str
    price: float


PRODUCTS: tuple[Product, ...] = (
    Product(1, "Trailhead Daypack", "Bags", 68.00),
    Product(2, "Summit 60L Pack", "Bags", 142.00),
    Product(3, "City Commuter Bag", "Bags", 54.50),
    Product(4, "Alpine Down Jacket", "Jackets", 220.00),
    Product(5, "Rain Shell", "Jackets", 95.00),
    Product(6, "Fleece Pullover", "Jackets", 60.00),
    Product(7, "Trail Runner Shoe", "Footwear", 130.00),
    Product(8, "Approach Shoe", "Footwear", 110.00),
    Product(9, "Camp Sandal", "Footwear", 35.00),
    Product(10, "Merino Socks", "Accessories", 18.00),
    Product(11, "Wool Beanie", "Accessories", 24.00),
    Product(12, "Insulated Bottle", "Accessories", 29.50),
)


def by_name(name: str) -> Product | None:
    return next((p for p in PRODUCTS if p.name == name), None)


def in_category(category: str) -> list[Product]:
    return [p for p in PRODUCTS if p.category == category]


def categories() -> list[str]:
    seen: list[str] = []
    for p in PRODUCTS:
        if p.category not in seen:
            seen.append(p.category)
    return seen
