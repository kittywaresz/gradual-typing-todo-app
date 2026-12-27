import argparse
from datetime import date

from gradual_todo_app.commands.const import DATE_FORMAT_STR


def parse_date(value: str) -> date:
    """Преобразует значение аргумента --due-date в дату дедлайна задачи

    Args:
        value (str): строка в формате YYYY-MM-DD

    Raises:
        argparse.ArgumentTypeError: дата не существует или строка не соответствует формату YYYY-MM-DD

    Returns:
        date: объект date, соответствующий переданной дате
    """
    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"Expected a valid date in {DATE_FORMAT_STR} format") from exc

    if parsed.isoformat() != value:
        raise argparse.ArgumentTypeError(f"Expected a date in {DATE_FORMAT_STR} format")

    return parsed


def parse_done(value: str) -> bool:
    """Преобразует значение аргумента --done в статус готовности задачи

    Args:
        value (str): строка "True" или "False" с учётом регистра

    Raises:
        argparse.ArgumentTypeError: передано любое другое значение

    Returns:
        bool: True для строки "True" и False для строки "False"
    """
    if value not in ("True", "False"):
        raise argparse.ArgumentTypeError("Expected True or False")

    return value == "True"
