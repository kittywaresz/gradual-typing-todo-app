from datetime import date, timedelta
from uuid import UUID

import pytest

from gradual_todo_app.business.ephemeral_tasks_manager import EphemeralTasksManager
from gradual_todo_app.business.task import TaskEntity, TaskPriority
from gradual_todo_app.business.tasks_manager import TaskManagerError, TaskNotFoundError
from gradual_todo_app.commands.handlers.edit import EditArgumentsNamespace, edit_handler


class TestEditHandler:
    @pytest.fixture()
    def args(self, manager: EphemeralTasksManager) -> EditArgumentsNamespace:
        args = EditArgumentsNamespace()
        args.id = manager.add_task("Черновик", priority=TaskPriority.LOW)
        args.title = None
        args.due_date = None
        args.priority = None
        args.done = None
        return args

    def test_updates_task_and_prints_id(
        self, manager: EphemeralTasksManager, args: EditArgumentsNamespace, capsys: pytest.CaptureFixture[str]
    ) -> None:
        tomorrow = date.today() + timedelta(days=1)
        args.title = "Записать урок"
        args.due_date = tomorrow
        args.priority = TaskPriority.HIGH
        args.done = True

        edit_handler(args, manager)

        assert manager.get_task(args.id) == TaskEntity("Записать урок", tomorrow, TaskPriority.HIGH, True)
        assert capsys.readouterr().out == f"Updated task {args.id}\n"

    def test_reopens_task_without_changing_other_fields(
        self, manager: EphemeralTasksManager, args: EditArgumentsNamespace
    ) -> None:
        manager.edit_task(args.id, done=True)
        args.done = False

        edit_handler(args, manager)

        assert manager.get_task(args.id) == TaskEntity("Черновик", date.today(), TaskPriority.LOW, False)

    def test_invalid_update_propagates_error(
        self, manager: EphemeralTasksManager, args: EditArgumentsNamespace, capsys: pytest.CaptureFixture[str]
    ) -> None:
        args.title = ""
        args.done = True

        with pytest.raises(TaskManagerError):
            edit_handler(args, manager)

        assert manager.get_task(args.id) == TaskEntity("Черновик", date.today(), TaskPriority.LOW, False)
        assert capsys.readouterr().out == ""

    def test_unknown_id_propagates_error(self, manager: EphemeralTasksManager, args: EditArgumentsNamespace) -> None:
        args.id = UUID(int=1)
        args.title = "Новый урок"

        with pytest.raises(TaskNotFoundError):
            edit_handler(args, manager)
