import argparse
from datetime import date
from typing import Literal
from uuid import UUID

from gradual_todo_app.business.task import TaskPriority
from gradual_todo_app.commands import const
from gradual_todo_app.commands.utils import parse_date, parse_done


class ArgumentsNamespace:
    """Хранит результат разбора аргументов командной строки"""

    subparser_name: Literal["add", "list", "show", "edit", "remove"]


def _configure_add_parser(parser: argparse.ArgumentParser) -> None:
    """Добавляет обязательный заголовок задачи и необязательные параметры --due-date и --priority

    Args:
        parser (argparse.ArgumentParser): парсер подкоманды add
    """
    parser.add_argument(
        "title",
        metavar="<task>",
        help=const.ADD_TITLE_HELP_MSG,
    )
    parser.add_argument(
        "--due-date",
        type=parse_date,
        help=const.ADD_DUE_DATE_HELP_MSG,
        default=date.today(),
        metavar=const.DATE_FORMAT_STR,
    )
    parser.add_argument(
        "--priority",
        type=TaskPriority,
        choices=TaskPriority,
        help=const.ADD_PRIORITY_HELP_MSG,
        default=TaskPriority.MEDIUM,
    )


def _configure_list_parser(parser: argparse.ArgumentParser) -> None:
    """Добавляет необязательные фильтры задач по дедлайну и приоритету

    Args:
        parser (argparse.ArgumentParser): парсер подкоманды list
    """
    parser.add_argument(
        "--due-date",
        type=parse_date,
        metavar=const.DATE_FORMAT_STR,
        help=const.LIST_DUE_DATE_HELP_MSG,
    )
    parser.add_argument(
        "--priority",
        type=TaskPriority,
        choices=TaskPriority,
        help=const.LIST_PRIORITY_HELP_MSG,
    )


def _configure_show_parser(parser: argparse.ArgumentParser) -> None:
    """Добавляет обязательный аргумент для указания UUID просматриваемой задачи

    Args:
        parser (argparse.ArgumentParser): парсер подкоманды show
    """
    parser.add_argument(
        "id",
        type=UUID,
        metavar="<id>",
        help=const.SHOW_ID_HELP_MSG,
    )


def _configure_edit_parser(parser: argparse.ArgumentParser) -> None:
    """Добавляет обязательный UUID задачи и параметры для изменения заголовка, дедлайна, приоритета и готовности

    Args:
        parser (argparse.ArgumentParser): парсер подкоманды edit
    """
    parser.add_argument(
        "id",
        type=UUID,
        metavar="<id>",
        help=const.EDIT_ID_HELP_MSG,
    )
    parser.add_argument(
        "--title",
        metavar="<title>",
        help=const.EDIT_TITLE_HELP_MSG,
    )
    parser.add_argument(
        "--due-date",
        type=parse_date,
        metavar=const.DATE_FORMAT_STR,
        help=const.EDIT_DUE_DATE_HELP_MSG,
    )
    parser.add_argument(
        "--priority",
        type=TaskPriority,
        choices=TaskPriority,
        help=const.EDIT_PRIORITY_HELP_MSG,
    )
    parser.add_argument(
        "--done",
        type=parse_done,
        metavar="{True,False}",
        help=const.EDIT_DONE_HELP_MSG,
    )


def _configure_remove_parser(parser: argparse.ArgumentParser) -> None:
    """Добавляет обязательный аргумент для указания UUID удаляемой задачи

    Args:
        parser (argparse.ArgumentParser): парсер подкоманды remove
    """
    parser.add_argument(
        "id",
        type=UUID,
        metavar="<id>",
        help=const.REMOVE_ID_HELP_MSG,
    )


def _build_parser() -> argparse.ArgumentParser:
    """Создаёт парсер командной строки и регистрирует подкоманды приложения

    Returns:
        argparse.ArgumentParser: парсер с настроенными подкомандами и их аргументами
    """
    parser = argparse.ArgumentParser(
        description=const.APP_DESCRIPTION,
        conflict_handler="resolve",
    )

    subparsers = parser.add_subparsers(
        dest="subparser_name",
        required=True,
    )

    add_parser = subparsers.add_parser(
        "add",
        help=const.ADD_COMMAND_HELP_MSG,
        description=const.ADD_COMMAND_HELP_MSG,
    )
    _configure_add_parser(add_parser)

    list_parser = subparsers.add_parser(
        "list",
        help=const.LIST_COMMAND_HELP_MSG,
        description=const.LIST_COMMAND_HELP_MSG,
    )
    _configure_list_parser(list_parser)

    show_parser = subparsers.add_parser(
        "show",
        help=const.SHOW_COMMAND_HELP_MSG,
        description=const.SHOW_COMMAND_HELP_MSG,
    )
    _configure_show_parser(show_parser)

    edit_parser = subparsers.add_parser(
        "edit",
        help=const.EDIT_COMMAND_HELP_MSG,
        description=const.EDIT_COMMAND_HELP_MSG,
    )
    _configure_edit_parser(edit_parser)

    remove_parser = subparsers.add_parser(
        "remove",
        help=const.REMOVE_COMMAND_HELP_MSG,
        description=const.REMOVE_COMMAND_HELP_MSG,
    )
    _configure_remove_parser(remove_parser)

    return parser


def parse_args(args: list[str]) -> ArgumentsNamespace:
    """Разбирает аргументы командной строки

    Args:
        args (list[str]): список аргументов без имени программы, например ["list", "--priority", "high"]

    Raises:
        SystemExit: с кодом 0 после вывода справки или с кодом 2 при ошибке разбора аргументов

    Returns:
        ArgumentsNamespace: объект с именем подкоманды в поле subparser_name и значениями её аргументов
    """
    parser = _build_parser()
    args_namespace = ArgumentsNamespace()
    return parser.parse_args(args, args_namespace)
