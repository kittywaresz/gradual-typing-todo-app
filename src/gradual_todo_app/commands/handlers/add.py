from datetime import date

from gradual_todo_app.business.task import TaskPriority
from gradual_todo_app.business.tasks_manager import TasksManager
from gradual_todo_app.commands.parser import ArgumentsNamespace


class AddArgumentsNamespace(ArgumentsNamespace):
    """Хранит аргументы подкоманды add"""

    title: str
    due_date: date | None
    priority: TaskPriority | None


def add_handler(
    args: AddArgumentsNamespace,
    tasks_manager: TasksManager,
) -> None:
    """Создаёт задачу и выводит её UUID

    Args:
        args (AddArgumentsNamespace): аргументы подкоманды add
        tasks_manager (TasksManager): менеджер задач

    Raises:
        TaskManagerError: заголовок или дедлайн задачи не прошёл проверку
    """
    task_id = tasks_manager.add_task(
        args.title,
        args.due_date,
        args.priority,
    )

    print(f"Added task {task_id}")
