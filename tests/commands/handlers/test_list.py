from datetime import date, timedelta

import pytest

from gradual_todo_app.business.ephemeral_tasks_manager import EphemeralTasksManager
from gradual_todo_app.business.task import TaskPriority
from gradual_todo_app.commands.handlers.list import ListArgumentsNamespace, list_handler


class TestListHandler:
    def test_prints_tasks_with_status(self, manager: EphemeralTasksManager, capsys: pytest.CaptureFixture[str]) -> None:
        today = date.today()
        task_id = manager.add_task("Записать урок", today, TaskPriority.HIGH)
        manager.edit_task(task_id, done=True)
        manager.add_task("Проверить задания", today, TaskPriority.LOW)
        args = ListArgumentsNamespace()
        args.due_date = None
        args.priority = None

        list_handler(args, manager)

        assert set(capsys.readouterr().out.splitlines()) == {
            f"[x] Записать урок (due {today}, priority high)",
            f"[ ] Проверить задания (due {today}, priority low)",
        }

    def test_applies_both_filters(self, manager: EphemeralTasksManager, capsys: pytest.CaptureFixture[str]) -> None:
        tomorrow = date.today() + timedelta(days=1)
        manager.add_task("Урок", tomorrow, TaskPriority.HIGH)
        manager.add_task("Другой срок", date.today(), TaskPriority.HIGH)
        manager.add_task("Другой приоритет", tomorrow, TaskPriority.LOW)
        args = ListArgumentsNamespace()
        args.due_date = tomorrow
        args.priority = TaskPriority.HIGH

        list_handler(args, manager)

        assert capsys.readouterr().out == f"[ ] Урок (due {tomorrow}, priority high)\n"
