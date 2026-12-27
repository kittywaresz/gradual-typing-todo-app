"""Интерактивный интерфейс командной строки для управления задачами"""

import shlex
import sys
from typing import assert_never, cast

from gradual_todo_app.business.ephemeral_tasks_manager import EphemeralTasksManager
from gradual_todo_app.business.tasks_manager import TaskManagerError, TaskNotFoundError, TasksManager
from gradual_todo_app.commands.handlers.add import AddArgumentsNamespace, add_handler
from gradual_todo_app.commands.handlers.edit import EditArgumentsNamespace, edit_handler
from gradual_todo_app.commands.handlers.list import ListArgumentsNamespace, list_handler
from gradual_todo_app.commands.handlers.remove import RemoveArgumentsNamespace, remove_handler
from gradual_todo_app.commands.handlers.show import ShowArgumentsNamespace, show_handler
from gradual_todo_app.commands.parser import parse_args


def run_command(
    args: list[str],
    tasks_manager: TasksManager,
) -> None:
    """Разбирает аргументы команды и вызывает обработчик выбранной подкоманды

    Args:
        args (list[str]): имя подкоманды и её аргументы без имени программы
        tasks_manager (TasksManager): менеджер задач текущей сессии

    Raises:
        SystemExit: с кодом 0 после вывода справки, 1 при ошибке менеджера задач
            или 2 при ошибке разбора аргументов
    """
    parsed_args = parse_args(args)
    try:
        match parsed_args.subparser_name:
            case "add":
                add_handler(cast(AddArgumentsNamespace, parsed_args), tasks_manager)
            case "list":
                list_handler(cast(ListArgumentsNamespace, parsed_args), tasks_manager)
            case "show":
                show_handler(cast(ShowArgumentsNamespace, parsed_args), tasks_manager)
            case "edit":
                edit_handler(cast(EditArgumentsNamespace, parsed_args), tasks_manager)
            case "remove":
                remove_handler(cast(RemoveArgumentsNamespace, parsed_args), tasks_manager)
            case _:
                assert_never(parsed_args.subparser_name)
    except TaskNotFoundError:
        print("Task not found. Check the task ID", file=sys.stderr)
        sys.exit(1)
    except TaskManagerError as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)


def main() -> None:
    """Запускает интерактивную сессию и хранит задачи в памяти до её завершения

    Пропускает пустые строки и продолжает чтение после ошибки разбора кавычек

    Завершает работу при достижении конца ввода

    Raises:
        SystemExit: при выводе справки или ошибке в run_command
    """
    tasks_manager = EphemeralTasksManager()

    while True:
        try:
            cmd = input("Insert a command: ")
        except EOFError:
            return

        try:
            args = shlex.split(cmd)
        except ValueError as exc:
            print(f"Invalid command: {exc}", file=sys.stderr)
            continue

        if args:
            run_command(args, tasks_manager)

        print()
