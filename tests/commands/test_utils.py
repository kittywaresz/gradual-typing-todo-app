import argparse
from datetime import date

import pytest

from gradual_todo_app.commands.utils import parse_date, parse_done


class TestUtils:
    def test_parse_date_accepts_leap_day(self) -> None:
        assert parse_date("2024-02-29") == date(2024, 2, 29)

    def test_parse_date_rejects_nonexistent_day(self) -> None:
        with pytest.raises(argparse.ArgumentTypeError, match="Expected a valid date in YYYY-MM-DD format"):
            parse_date("2023-02-29")

    @pytest.mark.parametrize(
        "value",
        [
            "2024-2-09",
            "2024-02-9",
            "09.02.2024",
        ],
    )
    def test_parse_date_requires_strict_format(self, value: str) -> None:
        with pytest.raises(argparse.ArgumentTypeError, match="YYYY-MM-DD"):
            parse_date(value)

    @pytest.mark.parametrize(
        ("value", "expected"),
        [
            ("True", True),
            ("False", False),
        ],
    )
    def test_parse_done_returns_bool(self, value: str, expected: bool) -> None:
        assert parse_done(value) is expected

    @pytest.mark.parametrize(
        "value",
        [
            "true",
            "false",
            "1",
            "0",
            "",
        ],
    )
    def test_parse_done_rejects_invalid_values(self, value: str) -> None:
        with pytest.raises(argparse.ArgumentTypeError, match="Expected True or False"):
            parse_done(value)
