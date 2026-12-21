from dataclasses import dataclass
from datetime import date, timedelta

from gradual_todo_app.business.task import TaskPriority


class TaskPriority:
    """Приоритет задачи"""

    # FIXME: добавьте базовый класс и элементы перечисления


class TaskValidationError(ValueError):
    """Возникает, если в задаче нарушены какие-то инварианты бизнес-логики"""


@dataclass
class TaskEntity:
    """Основная сущность нашей доменной логики - задача, которую нужно сделать"""

    title: ???
    due_date: ???
    priority: ???
    done: ???

    @classmethod
    def create(
        cls: type,
        title: ???,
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

        # FIXME:: допишите бизнес-логику

    def update(
        self,
        title: ??? = None,
        due_date: ??? = None,
        priority: ??? = None,
        done: ??? = None,
    ) -> ???:
        """Обновляет переданные поля задачи.

        Если для поля передано None, его значение сохраняется.
        Новый заголовок и новый дедлайн проверяются по тем же правилам, что и при создании.
        При ошибке валидации выбрасывается TaskValidationError, а все поля остаются прежними.
        """
        # FIXME:: допишите бизнес-логику
        pass

    def mark_as_done(self) -> ???:
        """Помечает задачу как выполненную"""
        self.done = True

    @staticmethod
    def _validate_title(title: ???) -> ???:
        # FIXME:: допишите бизнес-логику

        return title

    @staticmethod
    def _validate_due_date(due_date: date) -> date:
        today = date.today()

        if due_date < today:
            raise TaskValidationError("The due date must be today or later")

        # FIXME:: допишите бизнес-логику

        return due_date
