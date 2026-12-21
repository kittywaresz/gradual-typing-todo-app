from datetime import date
from typing import Protocol
from uuid import UUID


class TaskNotFoundError(ValueError):
    """Возникает, если задачи с указанным ID не существует"""


class TaskManagerError(ValueError):
    """Обертка для низкоуровневых исключений, который возникают в процессе работы менеджера"""


class TasksManager(Protocol):
    """Интерфейс менеджера задач."""

    def add_task(
        self,
        title: ???,
        due_date: ??? = None,
        priority: ??? = None,
    ) -> ???:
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

    def get_task(self, id_: ???) -> ???:
        """Возвращает задачу по ее ID

        Если такой задачи не существует, выбрасывает исключение `TaskNotFoundError`

        Args:
            id_ (UUID): ID задачи

        Returns:
            TaskEntity: экземпляр задачи
        """
        ...


    def get_tasks_list(self, due_date: ???, priority: ???) -> ???:
        """Возвращает список задач, которые соответсвуют переданным фильтрам

        Args:
            due_date (date): дата дедлайна
            priority (TaskPriority): приоритет задачи

        Returns:
            list[TaskEntity]: список задач, которые соответствуют фильтрам
        """
        ...

    def edit_task(
        self,
        id_: ???,
        title: ??? = None,
        due_date: ??? = None,
        priority: ??? = None,
        done: ??? = None,
    ) -> ???:
        """Изменяет задачу по ее ID

        Если такой задачи не существует, выбрасывает исключение `TaskNotFoundError`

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

    def delete_task(self, id_: ???) -> ???:
        """Удаляет задачу по ее ID

        Если такой задачи не существует, выбрасывает исключение `TaskNotFoundError`

        Args:
            id_ (UUID): ID задачи

        Returns:
            UUID: ID удаленной задачи
        """
        ...
