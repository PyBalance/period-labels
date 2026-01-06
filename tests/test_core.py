from datetime import date

import pytest

from period_labels.core import PeriodLabelMode, period_label


@pytest.mark.parametrize(
    "mode,start,end,expected",
    [
        (PeriodLabelMode.STRICT, date(2023, 12, 31), date(2024, 12, 31), "2023年12月31日至2024年12月31日"),
        (PeriodLabelMode.BALANCED, date(2023, 12, 31), date(2024, 12, 31), "2024年"),
        (PeriodLabelMode.FLEXIBLE, date(2023, 12, 31), date(2024, 12, 31), "2024年"),
        (PeriodLabelMode.STRICT, date(2024, 1, 1), date(2025, 1, 1), "2024年1月1日至2025年1月1日"),
        (PeriodLabelMode.BALANCED, date(2024, 1, 1), date(2025, 1, 1), "2024年"),
        (PeriodLabelMode.FLEXIBLE, date(2024, 1, 1), date(2025, 1, 1), "2024年"),
        (PeriodLabelMode.STRICT, date(2023, 12, 31), date(2025, 1, 1), "2023年12月31日至2025年1月1日"),
        (PeriodLabelMode.BALANCED, date(2023, 12, 31), date(2025, 1, 1), "2023年12月31日至2025年1月1日"),
        (PeriodLabelMode.FLEXIBLE, date(2023, 12, 31), date(2025, 1, 1), "2024年"),
        (PeriodLabelMode.STRICT, date(2024, 1, 1), date(2024, 12, 31), "2024年"),
        (PeriodLabelMode.BALANCED, date(2024, 1, 1), date(2024, 12, 31), "2024年"),
        (PeriodLabelMode.FLEXIBLE, date(2024, 1, 1), date(2024, 12, 31), "2024年"),
        (PeriodLabelMode.STRICT, date(2024, 1, 1), date(2024, 6, 30), "2024年1月至6月"),
        (PeriodLabelMode.STRICT, date(2023, 12, 31), date(2024, 6, 30), "2023年12月31日至2024年6月30日"),
        (PeriodLabelMode.BALANCED, date(2023, 12, 31), date(2024, 6, 30), "2024年1月至6月"),
        (PeriodLabelMode.FLEXIBLE, date(2023, 12, 31), date(2024, 6, 30), "2024年1月至6月"),
        (PeriodLabelMode.STRICT, date(2024, 1, 1), date(2024, 7, 1), "2024年1月1日至2024年7月1日"),
        (PeriodLabelMode.BALANCED, date(2024, 1, 1), date(2024, 7, 1), "2024年1月至6月"),
        (PeriodLabelMode.FLEXIBLE, date(2024, 1, 1), date(2024, 7, 1), "2024年1月至6月"),
        (PeriodLabelMode.STRICT, date(2023, 12, 31), date(2024, 7, 1), "2023年12月31日至2024年7月1日"),
        (PeriodLabelMode.BALANCED, date(2023, 12, 31), date(2024, 7, 1), "2023年12月31日至2024年7月1日"),
        (PeriodLabelMode.FLEXIBLE, date(2023, 12, 31), date(2024, 7, 1), "2024年1月至6月"),
    ],
)
def test_period_label(mode, start, end, expected):
    assert period_label(start, end, mode) == expected
