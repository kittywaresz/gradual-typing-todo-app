from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Any


class TaskPriority:
    """Приоритет задачи

    >>> TaskPriority.LOW == "low"
    True
    >>> TaskPriority.MEDIUM == "medium"
    True
    >>> TaskPriority.HIGH == "high"
    True
    """

    # FIXME: добавьте базовый класс и элементы перечисления


class TaskValidationError(ValueError):
    """Возникает, если в задаче нарушены какие-то инварианты бизнес-логики"""


@dataclass
class TaskEntity:
    """Основная сущность нашей доменной логики - задача, которую нужно сделать"""

    title: Any
    due_date: Any
    priority: Any
    done: Any

    @classmethod
    def create(
        cls: type[TaskEntity],
        title: Any,
        due_date: date,
        priority: TaskPriority,
    ) -> Any:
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

        # FIXME:: допишите бизнес-логику

    def update(
        self,
        title: Any = None,
        due_date: Any = None,
        priority: Any = None,
        done: Any = None,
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
        # FIXME:: допишите бизнес-логику
        pass

    def mark_as_done(self) -> Any:
        """Помечает задачу как выполненную"""
        self.done = True

    @staticmethod
    def _validate_title(title: Any) -> Any:
        # FIXME:: допишите бизнес-логику

        return title

    @staticmethod
    def _validate_due_date(due_date: date) -> date:
        today = date.today()

        if due_date < today:
            raise TaskValidationError("The due date must be today or later")

        # FIXME:: допишите бизнес-логику

        return due_date
