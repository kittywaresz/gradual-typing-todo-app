from typing import Any

from gradual_todo_app.business.tasks_manager import TasksManager
from gradual_todo_app.commands.parser import ArgumentsNamespace


class ShowArgumentsNamespace(ArgumentsNamespace):
    """Хранит аргументы подкоманды show"""

    id: Any


def show_handler(
    args: Any,
    tasks_manager: TasksManager,
) -> None:
    """Выводит UUID, заголовок, дедлайн, приоритет и статус готовности задачи

    Args:
        args: аргументы подкоманды show
        tasks_manager (TasksManager): менеджер задач

    Raises:
        TaskNotFoundError: задача с указанным UUID не найдена
    """
    # FIXME: допишите бизнес-логику
