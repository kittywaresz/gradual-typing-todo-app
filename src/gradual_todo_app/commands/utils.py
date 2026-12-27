from typing import Any


def parse_date(value: str) -> Any:
    """Преобразует значение аргумента --due-date в дату дедлайна задачи

    Args:
        value: строка в формате YYYY-MM-DD

    Raises:
        argparse.ArgumentTypeError: дата не существует или строка не соответствует формату YYYY-MM-DD

    Returns:
        Объект date, соответствующий переданной дате
    """
    # FIXME: допишите преобразование к типу


def parse_done(value: str) -> Any:
    """Преобразует значение аргумента --done в статус готовности задачи

    Args:
        value: строка "True" или "False" с учётом регистра

    Raises:
        argparse.ArgumentTypeError: передано любое другое значение

    Returns:
        True для строки "True" и False для строки "False"
    """
    # FIXME: допишите преобразование к типу
