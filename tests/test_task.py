from datetime import date

import pytest

from task import is_overdue


@pytest.mark.parametrize(
    ("due", "expected"),
    [
        (date(2025, 1, 1), True),
        (date(2025, 1, 2), False),
        (date(2025, 1, 3), False),
    ],
)
def test_overdue(due, expected):
    assert is_overdue(
        due, today=date(2025, 1, 2)
    ) == expected