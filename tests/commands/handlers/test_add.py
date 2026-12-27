from datetime import date, timedelta
from uuid import UUID

import pytest

from gradual_todo_app.business.ephemeral_tasks_manager import EphemeralTasksManager
from gradual_todo_app.business.task import TaskEntity, TaskPriority
from gradual_todo_app.business.tasks_manager import TaskManagerError
from gradual_todo_app.commands.handlers.add import AddArgumentsNamespace, add_handler


class TestAddHandler:
    def test_adds_task_and_prints_id(self, manager: EphemeralTasksManager, capsys: pytest.CaptureFixture[str]) -> None:
        tomorrow = date.today() + timedelta(days=1)
        args = AddArgumentsNamespace()
        args.title = "Записать урок"
        args.due_date = tomorrow
        args.priority = TaskPriority.HIGH

        add_handler(args, manager)

        output = capsys.readouterr().out
        task_id = UUID(output.removeprefix("Added task ").strip())
        assert output == f"Added task {task_id}\n"
        assert manager.get_task(task_id) == TaskEntity("Записать урок", tomorrow, TaskPriority.HIGH, False)

    def test_invalid_title_propagates_error(
        self, manager: EphemeralTasksManager, capsys: pytest.CaptureFixture[str]
    ) -> None:
        args = AddArgumentsNamespace()
        args.title = ""
        args.due_date = None
        args.priority = None

        with pytest.raises(TaskManagerError):
            add_handler(args, manager)

        assert manager.get_tasks_list(None, None) == []
        assert capsys.readouterr().out == ""
