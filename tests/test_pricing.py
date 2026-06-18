import pytest

from marginkit import (
    margin_from_cost_price, markup_from_cost_price,
    price_from_markup, price_from_margin, cost_from_price_margin,
    markup_to_margin, margin_to_markup, apply_markdown,
)


def test_margin():
    # cost 60, price 100 => margin 40%.
    assert margin_from_cost_price(60, 100) == pytest.approx(0.40)


def test_markup():
    # cost 60, price 100 => markup 66.67%.
    assert markup_from_cost_price(60, 100) == pytest.approx(40 / 60)


def test_margin_and_markup_differ():
    assert margin_from_cost_price(60, 100) != markup_from_cost_price(60, 100)


def test_price_from_markup():
    assert price_from_markup(60, 0.50) == pytest.approx(90)


def test_price_from_margin():
    # 40% margin on cost 60 => price 100.
    assert price_from_margin(60, 0.40) == pytest.approx(100)


def test_cost_from_price_margin():
    assert cost_from_price_margin(100, 0.40) == pytest.approx(60)


def test_price_margin_roundtrip():
    price = price_from_margin(60, 0.35)
    assert margin_from_cost_price(60, price) == pytest.approx(0.35)


def test_markup_to_margin():
    # markup 50% => margin 33.33%.
    assert markup_to_margin(0.50) == pytest.approx(1 / 3)


def test_margin_to_markup():
    # margin 33.33% => markup 50%.
    assert margin_to_markup(1 / 3) == pytest.approx(0.50)


def test_markup_margin_conversions_invert():
    for m in (0.1, 0.25, 0.5, 0.8):
        assert markup_to_margin(margin_to_markup(m)) == pytest.approx(m)


def test_apply_markdown():
    assert apply_markdown(100, 0.25) == pytest.approx(75)


def test_apply_markdown_full():
    assert apply_markdown(100, 1.0) == pytest.approx(0.0)


def test_margin_must_be_below_one():
    with pytest.raises(ValueError):
        price_from_margin(60, 1.0)
    with pytest.raises(ValueError):
        margin_to_markup(1.0)


def test_positive_validation():
    with pytest.raises(ValueError):
        margin_from_cost_price(0, 100)
    with pytest.raises(ValueError):
        price_from_markup(-1, 0.5)


def test_markdown_range():
    with pytest.raises(ValueError):
        apply_markdown(100, 1.5)
