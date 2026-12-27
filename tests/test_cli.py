from unittest.mock import Mock
from uuid import UUID

import pytest

from gradual_todo_app import cli
from gradual_todo_app.business.tasks_manager import TaskManagerError, TaskNotFoundError, TasksManager
from gradual_todo_app.commands.parser import ArgumentsNamespace

TASK_ID = str(UUID(int=1))


class TestRunCommand:
    @pytest.mark.parametrize(
        ("args", "handler_name"),
        [
            (["add", "Урок"], "add_handler"),
            (["list"], "list_handler"),
            (["show", TASK_ID], "show_handler"),
            (["edit", TASK_ID, "--done", "True"], "edit_handler"),
            (["remove", TASK_ID], "remove_handler"),
        ],
    )
    def test_dispatches_to_correct_handler(
        self,
        monkeypatch: pytest.MonkeyPatch,
        manager: TasksManager,
        args: list[str],
        handler_name: str,
    ) -> None:
        calls: list[str] = []

        def record_handler(parsed_args: ArgumentsNamespace, tasks_manager: TasksManager) -> None:
            assert tasks_manager is manager
            calls.append(parsed_args.subparser_name)

        monkeypatch.setattr(cli, handler_name, record_handler)

        cli.run_command(args, manager)

        assert calls == [args[0]]

    @pytest.mark.parametrize(
        ("error", "message"),
        [
            (TaskNotFoundError(), "Task not found. Check the task ID"),
            (TaskManagerError("Storage unavailable"), "Storage unavailable"),
        ],
    )
    def test_reports_handler_error(
        self,
        monkeypatch: pytest.MonkeyPatch,
        manager: TasksManager,
        capsys: pytest.CaptureFixture[str],
        error: TaskNotFoundError | TaskManagerError,
        message: str,
    ) -> None:
        monkeypatch.setattr(cli, "edit_handler", Mock(side_effect=error))

        with pytest.raises(SystemExit) as exc:
            cli.run_command(["edit", TASK_ID], manager)

        assert exc.value.code == 1
        output = capsys.readouterr()
        assert output.out == ""
        assert output.err.strip() == message

    def test_parser_error_prevents_dispatch(
        self,
        monkeypatch: pytest.MonkeyPatch,
        manager: TasksManager,
        capsys: pytest.CaptureFixture[str],
    ) -> None:
        handler = Mock()
        monkeypatch.setattr(cli, "show_handler", handler)

        with pytest.raises(SystemExit) as exc:
            cli.run_command(["show", "invalid"], manager)

        assert exc.value.code == 2
        assert "UUID" in capsys.readouterr().err
        handler.assert_not_called()
