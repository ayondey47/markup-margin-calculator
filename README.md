# Markup & Margin Calculator

[![tests](https://github.com/ayondey47/markup-margin-calculator/actions/workflows/tests.yml/badge.svg)](https://github.com/ayondey47/markup-margin-calculator/actions/workflows/tests.yml)

A dependency-free pricing calculator that clears up the classic **markup vs.
margin** confusion. Convert between cost, price, markup, and gross margin; price
to a target margin or markup; convert one to the other; and apply a markdown.

- **Markup** = profit ÷ **cost** — `(price − cost) / cost`
- **Margin** = profit ÷ **price** — `(price − cost) / price`

## Install

Python 3.10+ standard library only.

```bash
git clone https://github.com/ayondey47/markup-margin-calculator.git
cd markup-margin-calculator
```

## Usage

```bash
python cli.py analyze --cost 60 --price 100
#   Margin: 40.00%
#   Markup: 66.67%
#   Profit: 40.00

python cli.py price --cost 60 --margin 0.40     # Price: 100.00
python cli.py price --cost 60 --markup 0.50     # Price: 90.00

python cli.py convert --markup 0.50             # Markup 50% = margin 33.33%
```

## Library use

```python
from marginkit import (margin_from_cost_price, price_from_margin,
                       markup_to_margin, margin_to_markup, apply_markdown)

margin_from_cost_price(60, 100)    # 0.40
price_from_margin(60, 0.40)        # 100.0
markup_to_margin(0.50)             # 0.3333
margin_to_markup(1/3)              # 0.50
apply_markdown(100, 0.25)          # 75.0
```

Margins must be `< 1` (a 100% margin implies zero cost), which is validated. The
markup↔margin conversions are exact inverses — confirmed by the test suite.

## Tests

```bash
python -m pytest
```

15 tests cover the margin (40%) vs. markup (66.67%) distinction, price-from-margin
and price-from-markup, the price↔margin round-trip, markup↔margin conversions
inverting each other, markdown application, and the margin-below-1 / positive
validation.

## License

MIT — see [LICENSE](LICENSE).
