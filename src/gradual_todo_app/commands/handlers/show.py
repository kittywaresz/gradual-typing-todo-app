from uuid import UUID

from gradual_todo_app.business.tasks_manager import TasksManager
from gradual_todo_app.commands.parser import ArgumentsNamespace


class ShowArgumentsNamespace(ArgumentsNamespace):
    """Хранит аргументы подкоманды show"""

    id: UUID


def show_handler(
    args: ShowArgumentsNamespace,
    tasks_manager: TasksManager,
) -> None:
    """Выводит UUID, заголовок, дедлайн, приоритет и статус готовности задачи

    Args:
        args (ShowArgumentsNamespace): аргументы подкоманды show
        tasks_manager (TasksManager): менеджер задач

    Raises:
        TaskNotFoundError: задача с указанным UUID не найдена
    """
    task = tasks_manager.get_task(args.id)

    print(f"ID: {args.id}")
    print(f"Title: {task.title}")
    print(f"Due date: {task.due_date}")
    print(f"Priority: {task.priority}")
    print(f"Done: {task.done}")
