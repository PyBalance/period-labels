from __future__ import annotations

import argparse
from datetime import date
from importlib.metadata import PackageNotFoundError, version

from .core import PeriodLabelMode, period_label


def _pkg_version() -> str:
    try:
        return version("period-labels")
    except PackageNotFoundError:
        return "0.0.0"


def _parse_date(s: str) -> date:
    try:
        return date.fromisoformat(s)
    except ValueError as e:
        raise argparse.ArgumentTypeError(
            f"Invalid date: {s!r}. Expected YYYY-MM-DD"
        ) from e


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="period-label",
        description="Format a period label in Chinese (year / full months / date range).",
    )
    parser.add_argument("--start", required=True, type=_parse_date, help="Start date (YYYY-MM-DD)")
    parser.add_argument("--end", required=True, type=_parse_date, help="End date (YYYY-MM-DD)")
    parser.add_argument(
        "--mode",
        default=PeriodLabelMode.BALANCED.value,
        choices=[m.value for m in PeriodLabelMode],
        help=(
            "Mode: strict=no adjustment; balanced=adjust at most one end (start+1 or end-1); "
            "flexible=adjust both ends"
        ),
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {_pkg_version()}")

    args = parser.parse_args(argv)
    label = period_label(args.start, args.end, PeriodLabelMode(args.mode))
    print(label)
