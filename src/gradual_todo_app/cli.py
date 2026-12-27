"""Интерактивный интерфейс командной строки для управления задачами"""

import shlex
import sys
from typing import Any, assert_never, cast

from gradual_todo_app.business.ephemeral_tasks_manager import EphemeralTasksManager
from gradual_todo_app.business.tasks_manager import TaskManagerError, TaskNotFoundError, TasksManager
from gradual_todo_app.commands.handlers.add import AddArgumentsNamespace, add_handler
from gradual_todo_app.commands.parser import parse_args


def run_command(
    args: Any,
    tasks_manager: TasksManager,
) -> None:
    """Разбирает аргументы команды и вызывает обработчик выбранной подкоманды

    Args:
        args: имя подкоманды и её аргументы без имени программы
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
            # FIXME: допишите недостающие подкоманды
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
