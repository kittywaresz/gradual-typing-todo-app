from uuid import UUID

from gradual_todo_app.business.tasks_manager import TasksManager
from gradual_todo_app.commands.parser import ArgumentsNamespace


class RemoveArgumentsNamespace(ArgumentsNamespace):
    """Хранит аргументы подкоманды remove"""

    id: UUID


def remove_handler(
    args: RemoveArgumentsNamespace,
    tasks_manager: TasksManager,
) -> None:
    """Удаляет задачу и выводит её UUID

    Args:
        args (RemoveArgumentsNamespace): аргументы подкоманды remove
        tasks_manager (TasksManager): менеджер задач

    Raises:
        TaskNotFoundError: задача с указанным UUID не найдена
    """
    task_id = tasks_manager.delete_task(args.id)
    print(f"Removed task {task_id}")
