from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta
from enum import StrEnum


class TaskPriority(StrEnum):
    """Приоритет задачи

    >>> TaskPriority.LOW == "low"
    True
    >>> TaskPriority.MEDIUM == "medium"
    True
    >>> TaskPriority.HIGH == "high"
    True
    """

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class TaskValidationError(ValueError):
    """Возникает, если в задаче нарушены какие-то инварианты бизнес-логики"""


@dataclass
class TaskEntity:
    """Основная сущность нашей доменной логики - задача, которую нужно сделать"""

    title: str
    due_date: date
    priority: TaskPriority
    done: bool

    @classmethod
    def create(
        cls: type[TaskEntity],
        title: str,
        due_date: date,
        priority: TaskPriority,
    ) -> TaskEntity:
        """Создает новый экземпляр задачи

        Если есть какие-то нарушения валидации, выбрасывает `TaskValidationError`

        Args:
            title (str): описание задачи. Текст от от 1 до 255 символов
            due_date (date): дата дедлайна задачи. Не должна быть в прошлом или будущем больше чем на 300 дней вперед
            priority (TaskPriority): приоритет задачи

        Returns:
            TaskEntity: экземпляр задачи
        """
        title = cls._validate_title(title)
        due_date = cls._validate_due_date(due_date)

        return TaskEntity(
            title=title,
            due_date=due_date,
            priority=priority,
            done=False,
        )

    def update(
        self,
        title: str | None = None,
        due_date: date | None = None,
        priority: TaskPriority | None = None,
        done: bool | None = None,
    ) -> None:
        """Обновляет переданные поля задачи

        Если для поля передано None, его значение сохраняется

        Новый заголовок и новый дедлайн проверяются по тем же правилам, что и при создании

        При ошибке валидации выбрасывается TaskValidationError, а все поля остаются прежними

        Args:
            title (str | None): описание задачи. Текст от от 1 до 255 символов
            due_date (date | None ): дата дедлайна задачи. Не должна быть в прошлом или будущем больше чем на 300 дней вперед
            priority (TaskPriority | None): приоритет задачи
            done (bool | None): готовность задачи
        """
        new_title = self._validate_title(title) if title is not None else self.title
        new_due_date = self._validate_due_date(due_date) if due_date is not None else self.due_date

        self.title = new_title
        self.due_date = new_due_date

        if priority is not None:
            self.priority = priority

        if done is not None:
            self.done = done

    def mark_as_done(self) -> None:
        """Помечает задачу как выполненную"""
        self.done = True

    @staticmethod
    def _validate_title(title: str) -> str:
        if len(title) < 1 or len(title) > 255:
            raise TaskValidationError("The task title must be between 1 and 255 characters long")

        return title

    @staticmethod
    def _validate_due_date(due_date: date) -> date:
        today = date.today()

        if due_date < today:
            raise TaskValidationError("The due date must be today or later")

        if due_date > today + timedelta(days=300):
            raise TaskValidationError("The due date must be no more than 300 days from today")

        return due_date
