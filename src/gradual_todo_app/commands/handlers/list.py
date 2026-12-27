from datetime import date

from gradual_todo_app.business.task import TaskPriority
from gradual_todo_app.business.tasks_manager import TasksManager
from gradual_todo_app.commands.parser import ArgumentsNamespace


class ListArgumentsNamespace(ArgumentsNamespace):
    """Хранит фильтры подкоманды list

    Значение None отключает соответствующий фильтр
    """

    due_date: date | None
    priority: TaskPriority | None


def list_handler(
    args: ListArgumentsNamespace,
    tasks_manager: TasksManager,
) -> None:
    """Выводит задачи, соответствующие всем заданным фильтрам, по одной на строку

    Args:
        args (ListArgumentsNamespace): аргументы подкоманды list
        tasks_manager (TasksManager): менеджер задач
    """
    tasks = tasks_manager.get_tasks_list(
        args.due_date,
        args.priority,
    )
    for task in tasks:
        status = "x" if task.done else " "
        print(f"[{status}] {task.title} (due {task.due_date}, priority {task.priority})")
