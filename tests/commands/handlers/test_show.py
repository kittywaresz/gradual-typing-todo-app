from datetime import date
from uuid import UUID

import pytest

from gradual_todo_app.business.ephemeral_tasks_manager import EphemeralTasksManager
from gradual_todo_app.business.task import TaskPriority
from gradual_todo_app.business.tasks_manager import TaskNotFoundError
from gradual_todo_app.commands.handlers.show import ShowArgumentsNamespace, show_handler


class TestShowHandler:
    def test_prints_task_details(self, manager: EphemeralTasksManager, capsys: pytest.CaptureFixture[str]) -> None:
        today = date.today()
        args = ShowArgumentsNamespace()
        args.id = manager.add_task("Записать урок", today, TaskPriority.HIGH)
        manager.edit_task(args.id, done=True)

        show_handler(args, manager)

        assert capsys.readouterr().out.splitlines() == [
            f"ID: {args.id}",
            "Title: Записать урок",
            f"Due date: {today}",
            "Priority: high",
            "Done: True",
        ]

    def test_unknown_id_propagates_error(self, manager: EphemeralTasksManager) -> None:
        args = ShowArgumentsNamespace()
        args.id = UUID(int=1)

        with pytest.raises(TaskNotFoundError):
            show_handler(args, manager)
