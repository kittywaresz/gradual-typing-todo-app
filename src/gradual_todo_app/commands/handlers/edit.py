from datetime import date
from uuid import UUID

from gradual_todo_app.business.task import TaskPriority
from gradual_todo_app.business.tasks_manager import TasksManager
from gradual_todo_app.commands.parser import ArgumentsNamespace


class EditArgumentsNamespace(ArgumentsNamespace):
    """Хранит аргументы подкоманды edit

    Значение None оставляет соответствующее поле задачи без изменений
    """

    id: UUID
    title: str | None
    due_date: date | None
    priority: TaskPriority | None
    done: bool | None


def edit_handler(
    args: EditArgumentsNamespace,
    tasks_manager: TasksManager,
) -> None:
    """Обновляет указанные поля задачи и выводит её UUID

    Args:
        args (EditArgumentsNamespace): аргументы подкоманды edit
        tasks_manager (TasksManager): менеджер задач

    Raises:
        TaskNotFoundError: задача с указанным UUID не найдена
        TaskManagerError: новый заголовок или дедлайн задачи не прошёл проверку
    """
    task_id = tasks_manager.edit_task(
        args.id,
        title=args.title,
        due_date=args.due_date,
        priority=args.priority,
        done=args.done,
    )

    print(f"Updated task {task_id}")
