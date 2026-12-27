from typing import Any

from gradual_todo_app.business.tasks_manager import TasksManager
from gradual_todo_app.commands.parser import ArgumentsNamespace


class RemoveArgumentsNamespace(ArgumentsNamespace):
    """Хранит аргументы подкоманды remove"""

    id: Any


def remove_handler(
    args: Any,
    tasks_manager: TasksManager,
) -> None:
    """Удаляет задачу и выводит её UUID

    Args:
        args: аргументы подкоманды remove
        tasks_manager (TasksManager): менеджер задач

    Raises:
        TaskNotFoundError: задача с указанным UUID не найдена
    """
    # FIXME: допишите бизнес-логику
