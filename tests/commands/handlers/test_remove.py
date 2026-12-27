from uuid import UUID

import pytest

from gradual_todo_app.business.ephemeral_tasks_manager import EphemeralTasksManager
from gradual_todo_app.business.tasks_manager import TaskNotFoundError
from gradual_todo_app.commands.handlers.remove import RemoveArgumentsNamespace, remove_handler


class TestRemoveHandler:
    def test_removes_only_requested_task(
        self, manager: EphemeralTasksManager, capsys: pytest.CaptureFixture[str]
    ) -> None:
        other_id = manager.add_task("Записать урок")
        args = RemoveArgumentsNamespace()
        args.id = manager.add_task("Удалить черновик")

        remove_handler(args, manager)

        with pytest.raises(TaskNotFoundError):
            manager.get_task(args.id)
        assert manager.get_task(other_id).title == "Записать урок"
        assert capsys.readouterr().out == f"Removed task {args.id}\n"

    def test_unknown_id_propagates_error(self, manager: EphemeralTasksManager) -> None:
        args = RemoveArgumentsNamespace()
        args.id = UUID(int=1)

        with pytest.raises(TaskNotFoundError):
            remove_handler(args, manager)
