from dataclasses import dataclass, field
from datetime import date
from uuid import UUID, uuid4

from gradual_todo_app.business.task import (
    TaskEntity,
    TaskPriority,
    TaskValidationError,
)
from gradual_todo_app.business.tasks_manager import TaskManagerError, TaskNotFoundError

type TasksStorage = dict[UUID, TaskEntity]


@dataclass
class EphemeralTasksManager:
    """Реализация интерфейса менеджера задача. Хранит задачи в памяти"""

    _tasks: TasksStorage = field(default_factory=dict)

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
            due_date (datetime | None, optional): дата дедлайна задачи. По умолчанию None
            priority (TaskPriority | None, optional): приоритет задачи. По умолчанию None

        Returns:
            UUID: ID созданной задачи
        """
        due_date = due_date if due_date else date.today()
        priority = priority if priority else TaskPriority.MEDIUM

        try:
            task_id = uuid4()
            self._tasks[task_id] = TaskEntity.create(title, due_date, priority)
            return task_id
        except TaskValidationError as e:
            raise TaskManagerError(e) from e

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
        try:
            return self._tasks[id_]
        except KeyError:
            raise TaskNotFoundError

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

        return [
            task
            for task in self._tasks.values()
            if (due_date is None or task.due_date == due_date) and (priority is None or task.priority == priority)
        ]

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

        try:
            task_to_edit = self._tasks[id_]
        except KeyError:
            raise TaskNotFoundError

        try:
            task_to_edit.update(title=title, due_date=due_date, priority=priority, done=done)
        except TaskValidationError as e:
            raise TaskManagerError(e) from e

        return id_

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
        try:
            self._tasks[id_]
        except KeyError:
            raise TaskNotFoundError

        del self._tasks[id_]

        return id_
