from datetime import date
from typing import Protocol
from uuid import UUID

from gradual_todo_app.business.task import TaskEntity, TaskPriority


class TaskNotFoundError(ValueError):
    """Возникает, если задачи с указанным ID не существует"""


class TaskManagerError(ValueError):
    """Обертка для низкоуровневых исключений, который возникают в процессе работы менеджера"""


class TasksManager(Protocol):
    """Интерфейс менеджера задача"""

    def add_task(
        self,
        title: str,
        due_date: date | None = None,
        priority: TaskPriority | None = None,
    ) -> UUID:
        """Добавляет новую задачу и возвращает ее ID

        Если дата дедлайна не указана явно, нужно создать задачу с дедлайном сегодня

        Если приоритет не указан явно, нужно создать задачу со средним приоритетом

        Args:
            title (str): описание задачи
            due_date (date | None, optional): дата дедлайна задачи. По умолчанию None
            priority (TaskPriority | None, optional): приоритет задачи. По умолчанию None

        Returns:
            UUID: ID созданной задачи
        """
        ...

    def get_task(
        self,
        id_: UUID,
    ) -> TaskEntity:
        """Возвращает задачу по ее ID

        Если такой задачи не существует, выбрасывает исключение `TaskNotFoundError`

        Args:
            id_ (UUID): ID задачи

        Returns:
            TaskEntity: экземпляр задачи
        """
        ...

    def get_tasks_list(
        self,
        due_date: date | None,
        priority: TaskPriority | None,
    ) -> list[TaskEntity]:
        """Возвращает список задач, которые соответствуют переданным фильтрам

        Значение None отключает соответствующий фильтр

        Args:
            due_date (date | None): дата дедлайна
            priority (TaskPriority | None): приоритет задачи

        Returns:
            list[TaskEntity]: список задач, которые соответствуют фильтрам
        """
        ...

    def edit_task(
        self,
        id_: UUID,
        title: str | None = None,
        due_date: date | None = None,
        priority: TaskPriority | None = None,
        done: bool | None = None,
    ) -> UUID:
        """Изменяет задачу по ее ID

        Если такой задачи не существует, выбрасывает исключение `TaskNotFoundError`
        Если заголовок или дедлайн не проходят валидацию, выбрасывает `TaskManagerError`

        Если аргумент `title` не был передан, описание задачи не должно измениться

        Если аргумент `due_date` не был передан, дедлайн задачи не должен измениться

        Если аргумент `priority` не был передан, приоритет задачи не должен измениться

        Если аргумент `done` не был передан, готовность задачи не должна измениться

        Args:
            id_ (UUID): ID задачи
            title (str | None, optional): описание задачи. По умолчанию None
            due_date (date | None, optional): дата дедлайна задачи. По умолчанию None
            priority (TaskPriority | None, optional): приоритет задачи. По умолчанию None
            done (bool | None, optional): готовность задачи. По умолчанию None

        Returns:
            UUID: ID измененной задачи
        """
        ...

    def delete_task(
        self,
        id_: UUID,
    ) -> UUID:
        """Удаляет задачу по ее ID

        Если такой задачи не существует, выбрасывает исключение `TaskNotFoundError`

        Args:
            id_ (UUID): ID задачи

        Returns:
            UUID: ID удаленной задачи
        """
        ...
