"""Markup / margin / pricing conversions.

Definitions (the common point of confusion):
  * **Markup** is profit as a fraction of **cost**:    (price − cost) / cost
  * **Margin** is profit as a fraction of **price**:   (price − cost) / price

Rates are decimals (0.25 == 25%).
"""
from __future__ import annotations


def _check_positive(cost: float = None, price: float = None) -> None:
    if cost is not None and cost <= 0:
        raise ValueError("cost must be positive")
    if price is not None and price <= 0:
        raise ValueError("price must be positive")


def margin_from_cost_price(cost: float, price: float) -> float:
    """Gross margin: ``(price − cost) / price``."""
    _check_positive(cost, price)
    return (price - cost) / price


def markup_from_cost_price(cost: float, price: float) -> float:
    """Markup: ``(price − cost) / cost``."""
    _check_positive(cost, price)
    return (price - cost) / cost


def price_from_markup(cost: float, markup: float) -> float:
    """Selling price for a given markup on *cost*."""
    _check_positive(cost)
    if markup < 0:
        raise ValueError("markup cannot be negative")
    return cost * (1.0 + markup)


def price_from_margin(cost: float, margin: float) -> float:
    """Selling price that yields a target gross *margin*.

    ``price = cost / (1 − margin)``. Margin must be < 1.
    """
    _check_positive(cost)
    if not 0.0 <= margin < 1.0:
        raise ValueError("margin must be in [0, 1)")
    return cost / (1.0 - margin)


def cost_from_price_margin(price: float, margin: float) -> float:
    """Cost implied by a *price* and gross *margin*: ``price · (1 − margin)``."""
    _check_positive(price=price)
    if not 0.0 <= margin < 1.0:
        raise ValueError("margin must be in [0, 1)")
    return price * (1.0 - margin)


def markup_to_margin(markup: float) -> float:
    """Convert a markup to the equivalent margin: ``markup / (1 + markup)``."""
    if markup < 0:
        raise ValueError("markup cannot be negative")
    return markup / (1.0 + markup)


def margin_to_markup(margin: float) -> float:
    """Convert a margin to the equivalent markup: ``margin / (1 − margin)``."""
    if not 0.0 <= margin < 1.0:
        raise ValueError("margin must be in [0, 1)")
    return margin / (1.0 - margin)


def apply_markdown(price: float, markdown: float) -> float:
    """Apply a *markdown* (discount fraction) to a *price*."""
    _check_positive(price=price)
    if not 0.0 <= markdown <= 1.0:
        raise ValueError("markdown must be in [0, 1]")
    return price * (1.0 - markdown)
