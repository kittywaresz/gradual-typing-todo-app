from dataclasses import replace
from datetime import date, timedelta

import pytest

from gradual_todo_app.business import task as task_module
from gradual_todo_app.business.task import TaskEntity, TaskPriority, TaskValidationError


class TestTaskPriority:
    def test_instantiate_valid_priority(self) -> None:
        low_priority = TaskPriority("low")
        medium_priority = TaskPriority("medium")
        high_priority = TaskPriority("high")

        assert low_priority == TaskPriority.LOW
        assert medium_priority == TaskPriority.MEDIUM
        assert high_priority == TaskPriority.HIGH

    def test_instantiate_invalid_priority(self) -> None:
        with pytest.raises(ValueError) as e:
            TaskPriority("extra-high")

        assert str(e.value) == "'extra-high' is not a valid TaskPriority"


class TestTaskEntity:
    @pytest.fixture
    def today(self, monkeypatch: pytest.MonkeyPatch) -> date:
        fixed_date = date(2026, 12, 20)

        class FixedDate(date):
            @classmethod
            def today(cls) -> date:
                return fixed_date

        monkeypatch.setattr(task_module, "date", FixedDate)
        return fixed_date

    @pytest.mark.parametrize(
        "priority",
        [
            TaskPriority.LOW,
            TaskPriority.MEDIUM,
            TaskPriority.HIGH,
        ],
    )
    def test_create_preserves_fields_and_starts_as_not_done(self, today: date, priority: TaskPriority) -> None:
        title = "сделать крутой курс на Stepik"
        due_date = today + timedelta(days=5)

        task = TaskEntity.create(title, due_date, priority)

        assert task.title == title
        assert task.due_date == due_date
        assert task.priority is priority
        assert task.done is False

    @pytest.mark.parametrize("title_length", [1, 255])
    def test_create_accepts_title_length_boundaries(self, today: date, title_length: int) -> None:
        title = "я" * title_length

        task = TaskEntity.create(title, today + timedelta(days=5), TaskPriority.MEDIUM)

        assert task.title == title

    @pytest.mark.parametrize(
        "title",
        [
            # меньше 1 символа
            "",
            # больше 255 символов
            "x" * 256,
        ],
    )
    def test_create_rejects_invalid_title_length(self, today: date, title: str) -> None:
        with pytest.raises(TaskValidationError) as exc_info:
            TaskEntity.create(title, today + timedelta(days=5), TaskPriority.MEDIUM)

        assert str(exc_info.value) == "The task title must be between 1 and 255 characters long"

    @pytest.mark.parametrize("days_ahead", [0, 300])
    def test_create_accepts_due_date_boundaries(self, today: date, days_ahead: int) -> None:
        due_date = today + timedelta(days=days_ahead)

        task = TaskEntity.create("сделать крутой курс на Stepik", due_date, TaskPriority.MEDIUM)

        assert task.due_date == due_date

    @pytest.mark.parametrize(
        ("days_ahead", "message"),
        [
            (-1, "The due date must be today or later"),
            (301, "The due date must be no more than 300 days from today"),
        ],
    )
    def test_create_rejects_due_date_outside_allowed_range(
        self,
        today: date,
        days_ahead: int,
        message: str,
    ) -> None:
        due_date = today + timedelta(days=days_ahead)

        with pytest.raises(TaskValidationError) as exc_info:
            TaskEntity.create(
                "сделать крутой курс на Stepik",
                due_date,
                TaskPriority.MEDIUM,
            )

        assert str(exc_info.value) == message

    @pytest.fixture
    def overdue_task(self, today: date) -> TaskEntity:
        return TaskEntity("записать урок", today - timedelta(days=1), TaskPriority.MEDIUM, done=True)

    @pytest.mark.parametrize(("title_length", "days_ahead"), [(1, 0), (255, 300)])
    def test_update_accepts_boundaries_and_changes_all_fields(
        self, overdue_task: TaskEntity, today: date, title_length: int, days_ahead: int
    ) -> None:
        title = "я" * title_length
        due_date = today + timedelta(days=days_ahead)

        overdue_task.update(title=title, due_date=due_date, priority=TaskPriority.HIGH, done=False)

        assert overdue_task == TaskEntity(title, due_date, TaskPriority.HIGH, done=False)

    def test_update_only_title_preserves_other_fields(self, overdue_task: TaskEntity) -> None:
        new_title = "обновить урок"
        expected_task = replace(overdue_task, title=new_title)

        overdue_task.update(title=new_title)

        assert overdue_task == expected_task

    def test_update_rejects_300_character_title(self, overdue_task: TaskEntity) -> None:
        with pytest.raises(TaskValidationError, match="The task title must be between 1 and 255 characters long"):
            overdue_task.update(title="я" * 300)

    def test_update_rejects_due_date_301_days_ahead(self, overdue_task: TaskEntity, today: date) -> None:
        with pytest.raises(TaskValidationError, match="The due date must be no more than 300 days from today"):
            overdue_task.update(due_date=today + timedelta(days=301))

    def test_update_without_arguments_preserves_fields(self, overdue_task: TaskEntity) -> None:
        original_task = replace(overdue_task)

        overdue_task.update()

        assert overdue_task == original_task

    @pytest.mark.parametrize("title", ["", "я" * 256], ids=["empty", "too-long"])
    def test_update_rejects_invalid_title_and_preserves_fields(
        self, overdue_task: TaskEntity, today: date, title: str
    ) -> None:
        original_task = replace(overdue_task)

        with pytest.raises(TaskValidationError, match="The task title must be between 1 and 255 characters long"):
            overdue_task.update(title=title, due_date=today, priority=TaskPriority.HIGH, done=False)

        assert overdue_task == original_task

    @pytest.mark.parametrize(
        ("days_ahead", "message"),
        [
            (-1, "The due date must be today or later"),
            (301, "The due date must be no more than 300 days from today"),
        ],
    )
    def test_update_rejects_invalid_due_date_and_preserves_fields(
        self, overdue_task: TaskEntity, today: date, days_ahead: int, message: str
    ) -> None:
        original_task = replace(overdue_task)

        with pytest.raises(TaskValidationError, match=message):
            overdue_task.update(
                title="обновить урок",
                due_date=today + timedelta(days=days_ahead),
                priority=TaskPriority.HIGH,
                done=False,
            )

        assert overdue_task == original_task
