from datetime import date

import pytest

from task import is_overdue, validate_title


def test_title_normalization():
    assert validate_title("  Audit  ") == "Audit"


@pytest.mark.parametrize("title", ["", "   "])
def test_invalid_title(title):
    with pytest.raises(ValueError):
        validate_title(title)


def test_task_not_overdue():
    # Test écrit en 2024 : il dépend désormais de la date réelle.
    assert not is_overdue(date(2025, 1, 1))
