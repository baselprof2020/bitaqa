"""Command-line interface for bitaqa."""

from __future__ import annotations

import argparse
import sys

from .core import SIZES, THEMES, make_card


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bitaqa",
        description="Turn Arabic text into a beautifully designed PNG card.",
    )
    parser.add_argument("text", help="the Arabic text to put on the card")
    parser.add_argument(
        "-o",
        "--output",
        default="card.png",
        help="output PNG path (default: card.png)",
    )
    parser.add_argument(
        "--theme",
        default="midnight",
        choices=sorted(THEMES),
        help="colour theme (default: midnight)",
    )
    parser.add_argument(
        "--size",
        default="post",
        choices=sorted(SIZES),
        help="card size (default: post)",
    )
    parser.add_argument(
        "--subtitle",
        default=None,
        help="optional smaller line under the main text (e.g. a shop name)",
    )
    parser.add_argument(
        "--font-size",
        type=int,
        default=None,
        help="starting font size (still shrinks automatically to fit)",
    )
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        img = make_card(
            args.text,
            output=args.output,
            theme=args.theme,
            size=args.size,
            subtitle=args.subtitle,
            font_size=args.font_size,
        )
    except (ValueError, OSError) as exc:
        print(f"bitaqa: error: {exc}", file=sys.stderr)
        return 1
    print(f"Saved {args.output} ({img.size[0]}x{img.size[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
