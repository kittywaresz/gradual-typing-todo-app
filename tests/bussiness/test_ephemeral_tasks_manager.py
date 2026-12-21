from dataclasses import replace
from datetime import date, timedelta
from uuid import UUID

import pytest

from gradual_todo_app.business import task as task_module
from gradual_todo_app.business.ephemeral_tasks_manager import EphemeralTasksManager
from gradual_todo_app.business.task import TaskEntity, TaskPriority
from gradual_todo_app.business.tasks_manager import TaskManagerError, TaskNotFoundError


class TestEphemeralTasksManagerAddTask:
    @pytest.mark.parametrize(
        "expected_priority",
        [
            TaskPriority.LOW,
            TaskPriority.MEDIUM,
            TaskPriority.HIGH,
        ],
    )
    def test_add_valid_task_persists_in_memory(self, expected_priority: TaskPriority) -> None:
        expected_title = "сделать крутой курс на Stepik"
        expected_due_date = date.today() + timedelta(days=5)

        tasks_manager = EphemeralTasksManager()

        task_id = tasks_manager.add_task(
            expected_title,
            expected_due_date,
            expected_priority,
        )

        assert task_id is not None
        task = tasks_manager._tasks[task_id]
        assert task.title == expected_title
        assert task.due_date == expected_due_date
        assert task.priority == expected_priority
        assert task.done is False

    @pytest.mark.parametrize(
        "title",
        [
            # 1 символ
            "я",
            # 255 символов
            "я" * 255,
        ],
    )
    def test_add_accepts_title_length_boundaries(self, title: str) -> None:
        tasks_manager = EphemeralTasksManager()

        task_id = tasks_manager.add_task(title)

        assert tasks_manager._tasks[task_id].title == title

    @pytest.mark.parametrize("days_ahead", [0, 300])
    def test_add_accepts_due_date_boundaries(self, days_ahead: int) -> None:
        due_date = date.today() + timedelta(days=days_ahead)
        tasks_manager = EphemeralTasksManager()

        task_id = tasks_manager.add_task("сделать крутой курс на Stepik", due_date=due_date)

        assert tasks_manager._tasks[task_id].due_date == due_date

    @pytest.mark.parametrize(
        ("title"),
        [
            # меньше 1 символа
            "",
            # больше 255 символов
            "x" * 256,
        ],
    )
    def test_add_invalid_title_task_raises(self, title: str) -> None:
        tasks_manager = EphemeralTasksManager()

        with pytest.raises(TaskManagerError) as e:
            tasks_manager.add_task(
                title,
                date.today() + timedelta(days=5),
                TaskPriority.HIGH,
            )

        assert str(e.value) == "The task title must be between 1 and 255 characters long"

    def test_add_invalid_past_due_date_raises(self) -> None:
        tasks_manager = EphemeralTasksManager()

        with pytest.raises(TaskManagerError) as e:
            tasks_manager.add_task(
                "сделать крутой курс на Stepik",
                date.today() - timedelta(days=1),
            )

        assert str(e.value) == "The due date must be today or later"

    def test_add_invalid_future_due_date_raises(self) -> None:
        tasks_manager = EphemeralTasksManager()

        with pytest.raises(TaskManagerError) as e:
            tasks_manager.add_task(
                "сделать крутой курс на Stepik",
                date.today() + timedelta(days=301),
            )

        assert str(e.value) == "The due date must be no more than 300 days from today"

    def test_add_defaults_works_as_expected(self) -> None:
        tasks_manager = EphemeralTasksManager()

        task_id = tasks_manager.add_task("сделать крутой курс на Stepik")

        assert task_id is not None
        assert tasks_manager._tasks[task_id].due_date == date.today()
        assert tasks_manager._tasks[task_id].priority == TaskPriority.MEDIUM
        assert tasks_manager._tasks[task_id].done == False


class TestEphemeralTasksManagerGetTask:
    def test_get_returns_each_task_by_its_id(self) -> None:
        first_id = UUID(int=1)
        second_id = UUID(int=2)
        first_task = TaskEntity("записать урок", date(2026, 12, 26), TaskPriority.HIGH, done=False)
        second_task = TaskEntity("проверить задания", date(2026, 12, 31), TaskPriority.LOW, done=False)
        tasks_manager = EphemeralTasksManager(_tasks={first_id: first_task, second_id: second_task})

        assert tasks_manager.get_task(first_id) == first_task
        assert tasks_manager.get_task(second_id) == second_task

    def test_get_from_empty_manager_raises(self) -> None:
        tasks_manager = EphemeralTasksManager()

        with pytest.raises(TaskNotFoundError):
            tasks_manager.get_task(UUID(int=0))

    def test_get_unknown_id_with_existing_task_raises(self) -> None:
        task = TaskEntity("записать урок", date(2026, 12, 26), TaskPriority.HIGH, done=False)
        tasks_manager = EphemeralTasksManager(_tasks={UUID(int=1): task})

        with pytest.raises(TaskNotFoundError):
            tasks_manager.get_task(UUID(int=0))


class TestEphemeralTasksManagerGetTasksList:
    @pytest.mark.parametrize(
        ("due_date", "priority", "expected_titles"),
        [
            pytest.param(date(2026, 12, 26), TaskPriority.HIGH, ["записать урок", "проверить урок"], id="multiple"),
            pytest.param(date(2026, 12, 26), TaskPriority.LOW, ["обновить описание"], id="single"),
            pytest.param(date(2026, 12, 31), TaskPriority.LOW, [], id="no-combined-match"),
            pytest.param(
                date(2026, 12, 26), None, ["записать урок", "проверить урок", "обновить описание"], id="date-only"
            ),
            pytest.param(
                None, TaskPriority.HIGH, ["записать урок", "проверить урок", "опубликовать урок"], id="priority-only"
            ),
            pytest.param(
                None,
                None,
                ["записать урок", "проверить урок", "обновить описание", "опубликовать урок"],
                id="unfiltered",
            ),
        ],
    )
    def test_get_tasks_list_matches_active_filters(
        self, due_date: date | None, priority: TaskPriority | None, expected_titles: list[str]
    ) -> None:
        first_due_date = date(2026, 12, 26)
        second_due_date = date(2026, 12, 31)
        tasks_manager = EphemeralTasksManager(
            _tasks={
                UUID(int=1): TaskEntity("записать урок", first_due_date, TaskPriority.HIGH, done=False),
                UUID(int=2): TaskEntity("проверить урок", first_due_date, TaskPriority.HIGH, done=True),
                UUID(int=3): TaskEntity("обновить описание", first_due_date, TaskPriority.LOW, done=False),
                UUID(int=4): TaskEntity("опубликовать урок", second_due_date, TaskPriority.HIGH, done=False),
            }
        )

        tasks = tasks_manager.get_tasks_list(due_date, priority)

        assert sorted(task.title for task in tasks) == sorted(expected_titles)

    def test_get_tasks_list_from_empty_manager_returns_empty_list(self) -> None:
        tasks_manager = EphemeralTasksManager()

        assert tasks_manager.get_tasks_list(date(2026, 12, 26), TaskPriority.HIGH) == []

    @pytest.mark.parametrize(
        ("due_date", "priority"),
        [
            pytest.param("2026-12-26", TaskPriority.HIGH, id="string-date"),
            pytest.param(date(2026, 12, 26), "urgent", id="unknown-priority"),
        ],
    )
    def test_get_tasks_list_with_invalid_filter_returns_empty_list(
        self, due_date: date | str, priority: TaskPriority | str
    ) -> None:
        task = TaskEntity("записать урок", date(2026, 12, 26), TaskPriority.HIGH, done=False)
        tasks_manager = EphemeralTasksManager(_tasks={UUID(int=1): task})

        assert tasks_manager.get_tasks_list(due_date, priority) == []  # type: ignore[arg-type]


class TestEphemeralTasksManagerEditTask:
    task_id = UUID(int=1)

    @pytest.fixture
    def today(self, monkeypatch: pytest.MonkeyPatch) -> date:
        fixed_date = date(2026, 12, 21)

        class FixedDate(date):
            @classmethod
            def today(cls) -> date:
                return fixed_date

        monkeypatch.setattr(task_module, "date", FixedDate)
        return fixed_date

    @pytest.fixture
    def original_task(self, today: date) -> TaskEntity:
        return TaskEntity("записать урок", today - timedelta(days=1), TaskPriority.MEDIUM, done=True)

    @pytest.fixture
    def tasks_manager(self, original_task: TaskEntity) -> EphemeralTasksManager:
        return EphemeralTasksManager(_tasks={self.task_id: replace(original_task)})

    def test_edit_updates_all_fields_and_returns_original_id(
        self, tasks_manager: EphemeralTasksManager, today: date
    ) -> None:
        expected_task = TaskEntity("обновить урок", today + timedelta(days=5), TaskPriority.HIGH, done=False)

        edited_id = tasks_manager.edit_task(
            self.task_id,
            title=expected_task.title,
            due_date=expected_task.due_date,
            priority=expected_task.priority,
            done=expected_task.done,
        )

        assert edited_id == self.task_id
        assert tasks_manager.get_task(self.task_id) == expected_task

    @pytest.mark.parametrize("title", ["я", "я" * 255], ids=["min-length", "max-length"])
    def test_edit_changes_only_title_even_when_existing_due_date_has_passed(
        self, tasks_manager: EphemeralTasksManager, original_task: TaskEntity, title: str
    ) -> None:
        assert tasks_manager.edit_task(self.task_id, title=title) == self.task_id
        assert tasks_manager.get_task(self.task_id) == replace(original_task, title=title)

    @pytest.mark.parametrize("days_ahead", [0, 300])
    def test_edit_accepts_due_date_boundaries(
        self, tasks_manager: EphemeralTasksManager, original_task: TaskEntity, today: date, days_ahead: int
    ) -> None:
        due_date = today + timedelta(days=days_ahead)

        assert tasks_manager.edit_task(self.task_id, due_date=due_date) == self.task_id
        assert tasks_manager.get_task(self.task_id) == replace(original_task, due_date=due_date)

    def test_edit_without_changes_preserves_task(
        self, tasks_manager: EphemeralTasksManager, original_task: TaskEntity
    ) -> None:
        assert tasks_manager.edit_task(self.task_id) == self.task_id
        assert tasks_manager.get_task(self.task_id) == original_task

    @pytest.mark.parametrize("title", ["", "я" * 256], ids=["empty", "too-long"])
    def test_edit_rejects_invalid_title(
        self, tasks_manager: EphemeralTasksManager, original_task: TaskEntity, title: str
    ) -> None:
        with pytest.raises(TaskManagerError, match="The task title must be between 1 and 255 characters long"):
            tasks_manager.edit_task(self.task_id, title=title)

        assert tasks_manager.get_task(self.task_id) == original_task

    @pytest.mark.parametrize(
        ("days_ahead", "message"),
        [
            (-1, "The due date must be today or later"),
            (301, "The due date must be no more than 300 days from today"),
        ],
    )
    def test_edit_with_invalid_due_date_preserves_all_fields(
        self,
        tasks_manager: EphemeralTasksManager,
        original_task: TaskEntity,
        today: date,
        days_ahead: int,
        message: str,
    ) -> None:
        with pytest.raises(TaskManagerError, match=message):
            tasks_manager.edit_task(
                self.task_id,
                title="обновить урок",
                due_date=today + timedelta(days=days_ahead),
                priority=TaskPriority.HIGH,
                done=False,
            )

        assert tasks_manager.get_task(self.task_id) == original_task

    def test_edit_unknown_id_raises(self, tasks_manager: EphemeralTasksManager) -> None:
        with pytest.raises(TaskNotFoundError):
            tasks_manager.edit_task(UUID(int=0), title="обновить урок")


class TestEphemeralTasksManagerDeleteTask:
    def test_delete_existing_task_returns_its_id_and_preserves_other_task(self) -> None:
        deleted_id = UUID(int=1)
        remaining_id = UUID(int=2)
        task_to_delete = TaskEntity("записать урок", date(2026, 12, 26), TaskPriority.HIGH, done=False)
        remaining_task = TaskEntity("проверить задания", date(2026, 12, 31), TaskPriority.LOW, done=True)
        tasks_manager = EphemeralTasksManager(
            _tasks={deleted_id: task_to_delete, remaining_id: replace(remaining_task)}
        )

        assert tasks_manager.delete_task(deleted_id) == deleted_id

        with pytest.raises(TaskNotFoundError):
            tasks_manager.get_task(deleted_id)

        assert tasks_manager.get_task(remaining_id) == remaining_task

    def test_delete_unknown_id_preserves_existing_task(self) -> None:
        existing_id = UUID(int=1)
        existing_task = TaskEntity("записать урок", date(2026, 12, 26), TaskPriority.HIGH, done=False)
        tasks_manager = EphemeralTasksManager(_tasks={existing_id: replace(existing_task)})

        with pytest.raises(TaskNotFoundError):
            tasks_manager.delete_task(UUID(int=0))

        assert tasks_manager.get_task(existing_id) == existing_task

    def test_delete_from_empty_manager_raises(self) -> None:
        tasks_manager = EphemeralTasksManager()

        with pytest.raises(TaskNotFoundError):
            tasks_manager.delete_task(UUID(int=0))

    def test_delete_same_task_twice_raises_on_second_call(self) -> None:
        task_id = UUID(int=1)
        task = TaskEntity("записать урок", date(2026, 12, 26), TaskPriority.HIGH, done=False)
        tasks_manager = EphemeralTasksManager(_tasks={task_id: task})
        tasks_manager.delete_task(task_id)

        with pytest.raises(TaskNotFoundError):
            tasks_manager.delete_task(task_id)
