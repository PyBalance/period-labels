from __future__ import annotations

import calendar
from dataclasses import dataclass
from datetime import date, timedelta
from enum import Enum


@dataclass(frozen=True)
class PeriodItem:
    start_date: date
    end_date: date


class PeriodLabelMode(str, Enum):
    STRICT = "strict"  # 必须闭区间（不纠偏）
    BALANCED = "balanced"  # 最多允许一个开区间（最多纠偏一侧）
    FLEXIBLE = "flexible"  # 前后都可开区间（允许纠偏两侧）


def _last_day_of_month(d: date) -> int:
    return calendar.monthrange(d.year, d.month)[1]


def _is_full_year(start: date, end: date) -> bool:
    return (
        start.year == end.year
        and start.month == 1
        and start.day == 1
        and end.month == 12
        and end.day == 31
    )


def _is_full_months(start: date, end: date) -> bool:
    return start.day == 1 and end.day == _last_day_of_month(end)


def _can_shift_start_open_left(start: date) -> bool:
    return (start + timedelta(days=1)).day == 1


def _can_shift_end_open_right(end: date) -> bool:
    return end.day == 1


def _select_effective_range_for_label(
    start: date, end: date, mode: PeriodLabelMode
) -> tuple[date, date, str | None]:
    """
    在 STRICT/BALANCED/FLEXIBLE 下，允许对“开区间”做最多 N 次纠偏：
      - start + 1 day（疑似左开）
      - end   - 1 day（疑似右开）
    只在纠偏后能形成“整年/整月”时才采用纠偏，否则保持原样（避免误判）。
    """

    max_open = {
        PeriodLabelMode.STRICT: 0,
        PeriodLabelMode.BALANCED: 1,
        PeriodLabelMode.FLEXIBLE: 2,
    }[mode]

    shift_start_ok = _can_shift_start_open_left(start)
    shift_end_ok = _can_shift_end_open_right(end)

    candidates: list[tuple[date, date, int]] = [(start, end, 0)]
    if shift_start_ok:
        candidates.append((start + timedelta(days=1), end, 1))
    if shift_end_ok:
        candidates.append((start, end - timedelta(days=1), 1))
    if shift_start_ok and shift_end_ok:
        candidates.append((start + timedelta(days=1), end - timedelta(days=1), 2))

    candidates = [(s, e, k) for (s, e, k) in candidates if s <= e and k <= max_open]

    year_like = [(s, e, k) for (s, e, k) in candidates if _is_full_year(s, e)]
    if year_like:
        s, e, _ = sorted(year_like, key=lambda x: x[2])[0]
        return s, e, "year"

    month_like = [(s, e, k) for (s, e, k) in candidates if _is_full_months(s, e)]
    if month_like:
        s, e, _ = sorted(month_like, key=lambda x: x[2])[0]
        return s, e, "months"

    return start, end, None


def period_label(
    start: date, end: date, mode: PeriodLabelMode = PeriodLabelMode.BALANCED
) -> str:
    if start is None or end is None:
        raise ValueError("start/end cannot be None")
    if start > end:
        raise ValueError("start must be <= end")

    eff_start, eff_end, kind = _select_effective_range_for_label(start, end, mode)

    if kind == "year":
        return f"{eff_end.year}年"

    if kind == "months":
        if eff_start.year == eff_end.year and eff_start.month == eff_end.month:
            return f"{eff_start.year}年{eff_start.month}月"
        if eff_start.year == eff_end.year:
            return f"{eff_start.year}年{eff_start.month}月至{eff_end.month}月"
        return f"{eff_start.year}年{eff_start.month}月至{eff_end.year}年{eff_end.month}月"

    return (
        f"{start.year}年{start.month}月{start.day}日"
        f"至"
        f"{end.year}年{end.month}月{end.day}日"
    )
