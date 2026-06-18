"""marginkit — dependency-free markup, margin, and pricing maths.

Convert between cost, price, markup, and gross margin; price to a target margin;
and apply a markdown — the everyday retail/wholesale pricing calculations.
"""
from .pricing import (
    margin_from_cost_price,
    markup_from_cost_price,
    price_from_markup,
    price_from_margin,
    cost_from_price_margin,
    markup_to_margin,
    margin_to_markup,
    apply_markdown,
)

__all__ = [
    "margin_from_cost_price",
    "markup_from_cost_price",
    "price_from_markup",
    "price_from_margin",
    "cost_from_price_margin",
    "markup_to_margin",
    "margin_to_markup",
    "apply_markdown",
]
