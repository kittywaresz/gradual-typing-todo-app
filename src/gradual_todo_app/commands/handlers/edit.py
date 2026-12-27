from typing import Any

from gradual_todo_app.business.tasks_manager import TasksManager
from gradual_todo_app.commands.parser import ArgumentsNamespace


class EditArgumentsNamespace(ArgumentsNamespace):
    """Хранит аргументы подкоманды edit

    Значение None оставляет соответствующее поле задачи без изменений
    """

    id: Any
    title: Any
    due_date: Any
    priority: Any
    done: Any


def edit_handler(
    args: Any,
    tasks_manager: TasksManager,
) -> None:
    """Обновляет указанные поля задачи и выводит её UUID

    Args:
        args: аргументы подкоманды edit
        tasks_manager (TasksManager): менеджер задач

    Raises:
        TaskNotFoundError: задача с указанным UUID не найдена
        TaskManagerError: новый заголовок или дедлайн задачи не прошёл проверку
    """
    # FIXME: допишите бизнес-логику
