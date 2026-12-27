from typing import Final

DATE_FORMAT_STR: Final[str] = "YYYY-MM-DD"

APP_DESCRIPTION: Final[str] = "Manage tasks from the command line"

ADD_COMMAND_HELP_MSG: Final[str] = "Add a new task to the list"
ADD_TITLE_HELP_MSG: Final[str] = "Title of the task to add"
ADD_DUE_DATE_HELP_MSG: Final[str] = "The task becomes overdue after this date (default: %(default)s)"
ADD_PRIORITY_HELP_MSG: Final[str] = "Priority of the task (default: %(default)s)"

LIST_COMMAND_HELP_MSG: Final[str] = "List tasks, with optional filters for due date and priority"
LIST_DUE_DATE_HELP_MSG: Final[str] = "Show only tasks with the specified due date"
LIST_PRIORITY_HELP_MSG: Final[str] = "Show only tasks with the specified priority"

SHOW_COMMAND_HELP_MSG: Final[str] = "Show the details of a task by ID"
SHOW_ID_HELP_MSG: Final[str] = "ID of the task to view in detail"

EDIT_COMMAND_HELP_MSG: Final[str] = "Update a task by ID"
EDIT_ID_HELP_MSG: Final[str] = "ID of the task to edit"
EDIT_TITLE_HELP_MSG: Final[str] = "New task title"
EDIT_DUE_DATE_HELP_MSG: Final[str] = "New task due date"
EDIT_PRIORITY_HELP_MSG: Final[str] = "New task priority"
EDIT_DONE_HELP_MSG: Final[str] = "Whether the task is complete"

REMOVE_COMMAND_HELP_MSG: Final[str] = "Remove a task from the list by ID"
REMOVE_ID_HELP_MSG: Final[str] = "ID of the task to remove"
