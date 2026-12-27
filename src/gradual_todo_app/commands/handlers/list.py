from typing import Any

from gradual_todo_app.business.tasks_manager import TasksManager
from gradual_todo_app.commands.parser import ArgumentsNamespace


class ListArgumentsNamespace(ArgumentsNamespace):
    """Хранит фильтры подкоманды list

    Значение None отключает соответствующий фильтр
    """

    due_date: Any
    priority: Any


def list_handler(
    args: Any,
    tasks_manager: TasksManager,
) -> None:
    """Выводит задачи, соответствующие всем заданным фильтрам, по одной на строку

    Args:
        args: аргументы подкоманды list
        tasks_manager (TasksManager): менеджер задач
    """
    # FIXME: допишите бизнес-логику
