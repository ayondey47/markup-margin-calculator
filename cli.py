#!/usr/bin/env python3
"""Command-line interface for marginkit.

    python cli.py analyze --cost 60 --price 100
    python cli.py price --cost 60 --margin 0.40
    python cli.py price --cost 60 --markup 0.50
    python cli.py convert --markup 0.50
"""
import argparse

from marginkit import (
    margin_from_cost_price, markup_from_cost_price,
    price_from_margin, price_from_markup,
    markup_to_margin, margin_to_markup, apply_markdown,
)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Markup / margin / pricing calculator.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("analyze", help="margin & markup from cost and price")
    a.add_argument("--cost", type=float, required=True)
    a.add_argument("--price", type=float, required=True)
    a.add_argument("--markdown", type=float, default=None, help="apply a discount")

    p = sub.add_parser("price", help="price from cost + target margin/markup")
    p.add_argument("--cost", type=float, required=True)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--margin", type=float)
    g.add_argument("--markup", type=float)

    c = sub.add_parser("convert", help="convert between markup and margin")
    g2 = c.add_mutually_exclusive_group(required=True)
    g2.add_argument("--markup", type=float)
    g2.add_argument("--margin", type=float)

    args = parser.parse_args(argv)
    if args.cmd == "analyze":
        print(f"Margin: {margin_from_cost_price(args.cost, args.price) * 100:.2f}%")
        print(f"Markup: {markup_from_cost_price(args.cost, args.price) * 100:.2f}%")
        print(f"Profit: {args.price - args.cost:,.2f}")
        if args.markdown is not None:
            new_price = apply_markdown(args.price, args.markdown)
            print(f"After {args.markdown*100:.0f}% markdown: price {new_price:,.2f}, "
                  f"margin {margin_from_cost_price(args.cost, new_price) * 100:.2f}%")
    elif args.cmd == "price":
        if args.margin is not None:
            print(f"Price: {price_from_margin(args.cost, args.margin):,.2f}")
        else:
            print(f"Price: {price_from_markup(args.cost, args.markup):,.2f}")
    elif args.cmd == "convert":
        if args.markup is not None:
            print(f"Markup {args.markup*100:.2f}% = margin "
                  f"{markup_to_margin(args.markup) * 100:.2f}%")
        else:
            print(f"Margin {args.margin*100:.2f}% = markup "
                  f"{margin_to_markup(args.margin) * 100:.2f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
