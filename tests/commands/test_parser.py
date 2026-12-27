from datetime import date
from typing import cast
from uuid import UUID

import pytest

from gradual_todo_app.business.task import TaskPriority
from gradual_todo_app.commands.handlers.add import AddArgumentsNamespace
from gradual_todo_app.commands.handlers.edit import EditArgumentsNamespace
from gradual_todo_app.commands.handlers.list import ListArgumentsNamespace
from gradual_todo_app.commands.handlers.remove import RemoveArgumentsNamespace
from gradual_todo_app.commands.handlers.show import ShowArgumentsNamespace
from gradual_todo_app.commands.parser import parse_args

TASK_ID = UUID(int=1)


def read_help(
    capsys: pytest.CaptureFixture[str],
    *args: str,
) -> str:
    with pytest.raises(SystemExit) as exc:
        parse_args([*args, "--help"])

    assert exc.value.code == 0
    output = capsys.readouterr()
    assert output.err == ""
    return " ".join(output.out.split())


def assert_parse_error(
    capsys: pytest.CaptureFixture[str],
    args: list[str],
    message: str,
) -> None:
    with pytest.raises(SystemExit) as exc:
        parse_args(args)

    assert exc.value.code == 2
    output = capsys.readouterr()
    assert output.out == ""
    assert message in output.err


class TestMainParser:
    def test_help(self, capsys: pytest.CaptureFixture[str]) -> None:
        help_text = read_help(capsys)
        assert "Manage tasks from the command line" in help_text
        assert "add Add a new task to the list" in help_text
        assert "list List tasks, with optional filters for due date and priority" in help_text
        assert "show Show the details of a task by ID" in help_text
        assert "edit Update a task by ID" in help_text
        assert "remove Remove a task from the list by ID" in help_text
        assert "show this help message and exit" in help_text

    def test_missing_command(self, capsys: pytest.CaptureFixture[str]) -> None:
        assert_parse_error(capsys, [], "the following arguments are required")

    def test_unknown_command(self, capsys: pytest.CaptureFixture[str]) -> None:
        assert_parse_error(capsys, ["unknown"], "invalid choice: 'unknown'")


class TestAddParser:
    def test_help(self, capsys: pytest.CaptureFixture[str]) -> None:
        help_text = read_help(capsys, "add")
        assert "Add a new task to the list" in help_text
        assert "<task> Title of the task to add" in help_text
        assert f"--due-date YYYY-MM-DD The task becomes overdue after this date (default: {date.today()})" in help_text
        assert "--priority {low,medium,high} Priority of the task (default: medium)" in help_text

    def test_default_arguments(self) -> None:
        args = cast(AddArgumentsNamespace, parse_args(["add", "Купить молоко"]))
        assert args.subparser_name == "add"
        assert args.title == "Купить молоко"
        assert args.due_date == date.today()
        assert args.priority is TaskPriority.MEDIUM

    def test_explicit_arguments(self) -> None:
        args = cast(
            AddArgumentsNamespace,
            parse_args(["add", "Урок", "--due-date", "2027-01-15", "--priority", "high"]),
        )
        assert args.title == "Урок"
        assert args.due_date == date(2027, 1, 15)
        assert args.priority is TaskPriority.HIGH

    @pytest.mark.parametrize(
        ("args", "message"),
        [
            ([], "required: <task>"),
            (["Урок", "--due-date", "2027-02-30"], "YYYY-MM-DD"),
            (["Урок", "--priority", "urgent"], "argument --priority"),
        ],
    )
    def test_invalid_arguments(self, capsys: pytest.CaptureFixture[str], args: list[str], message: str) -> None:
        assert_parse_error(capsys, ["add", *args], message)


class TestListParser:
    def test_help(self, capsys: pytest.CaptureFixture[str]) -> None:
        help_text = read_help(capsys, "list")
        assert "List tasks, with optional filters for due date and priority" in help_text
        assert "--due-date YYYY-MM-DD Show only tasks with the specified due date" in help_text
        assert "--priority {low,medium,high} Show only tasks with the specified priority" in help_text

    @pytest.mark.parametrize(
        ("options", "due_date", "priority"),
        [
            ([], None, None),
            (["--due-date", "2027-01-15"], date(2027, 1, 15), None),
            (["--priority", "low"], None, TaskPriority.LOW),
            (["--due-date", "2027-01-15", "--priority", "high"], date(2027, 1, 15), TaskPriority.HIGH),
        ],
    )
    def test_filters(self, options: list[str], due_date: date | None, priority: TaskPriority | None) -> None:
        args = cast(ListArgumentsNamespace, parse_args(["list", *options]))
        assert args.subparser_name == "list"
        assert args.due_date == due_date
        assert args.priority is priority

    @pytest.mark.parametrize(
        ("options", "message"),
        [
            (["--due-date", "2027-1-5"], "YYYY-MM-DD"),
            (["--priority", "urgent"], "argument --priority"),
        ],
    )
    def test_invalid_filters(self, capsys: pytest.CaptureFixture[str], options: list[str], message: str) -> None:
        assert_parse_error(capsys, ["list", *options], message)


class TestShowParser:
    def test_help(self, capsys: pytest.CaptureFixture[str]) -> None:
        help_text = read_help(capsys, "show")
        assert "Show the details of a task by ID" in help_text
        assert "<id> ID of the task to view in detail" in help_text

    def test_task_id(self) -> None:
        args = cast(ShowArgumentsNamespace, parse_args(["show", str(TASK_ID)]))
        assert args.subparser_name == "show"
        assert args.id == TASK_ID

    def test_missing_id(self, capsys: pytest.CaptureFixture[str]) -> None:
        assert_parse_error(capsys, ["show"], "required: <id>")

    def test_invalid_id(self, capsys: pytest.CaptureFixture[str]) -> None:
        assert_parse_error(capsys, ["show", "bad-id"], "invalid UUID")


class TestEditParser:
    def test_help(self, capsys: pytest.CaptureFixture[str]) -> None:
        help_text = read_help(capsys, "edit")
        assert "Update a task by ID" in help_text
        assert "<id> ID of the task to edit" in help_text
        assert "--title <title> New task title" in help_text
        assert "--due-date YYYY-MM-DD New task due date" in help_text
        assert "--priority {low,medium,high} New task priority" in help_text
        assert "--done {True,False} Whether the task is complete" in help_text

    @pytest.mark.parametrize(
        ("options", "title", "due_date", "priority", "done"),
        [
            ([], None, None, None, None),
            (["--title", "Новый урок"], "Новый урок", None, None, None),
            (["--due-date", "2027-01-15"], None, date(2027, 1, 15), None, None),
            (["--priority", "medium"], None, None, TaskPriority.MEDIUM, None),
            (["--done", "True"], None, None, None, True),
            (["--done", "False"], None, None, None, False),
        ],
    )
    def test_edit_fields(
        self,
        options: list[str],
        title: str | None,
        due_date: date | None,
        priority: TaskPriority | None,
        done: bool | None,
    ) -> None:
        args = cast(EditArgumentsNamespace, parse_args(["edit", str(TASK_ID), *options]))
        assert args.subparser_name == "edit"
        assert args.id == TASK_ID
        assert args.title == title
        assert args.due_date == due_date
        assert args.priority is priority
        assert args.done is done

    @pytest.mark.parametrize(
        ("args", "message"),
        [
            ([], "required: <id>"),
            (["bad-id"], "invalid UUID"),
            ([str(TASK_ID), "--title"], "expected one argument"),
            ([str(TASK_ID), "--due-date", "15.01.2027"], "YYYY-MM-DD"),
            ([str(TASK_ID), "--priority", "urgent"], "argument --priority"),
            ([str(TASK_ID), "--done", "false"], "Expected True or False"),
        ],
    )
    def test_invalid_arguments(self, capsys: pytest.CaptureFixture[str], args: list[str], message: str) -> None:
        assert_parse_error(capsys, ["edit", *args], message)


class TestRemoveParser:
    def test_help(self, capsys: pytest.CaptureFixture[str]) -> None:
        help_text = read_help(capsys, "remove")
        assert "Remove a task from the list by ID" in help_text
        assert "<id> ID of the task to remove" in help_text

    def test_task_id(self) -> None:
        args = cast(RemoveArgumentsNamespace, parse_args(["remove", str(TASK_ID)]))
        assert args.subparser_name == "remove"
        assert args.id == TASK_ID

    def test_missing_id(self, capsys: pytest.CaptureFixture[str]) -> None:
        assert_parse_error(capsys, ["remove"], "required: <id>")

    def test_invalid_id(self, capsys: pytest.CaptureFixture[str]) -> None:
        assert_parse_error(capsys, ["remove", "bad-id"], "invalid UUID")
