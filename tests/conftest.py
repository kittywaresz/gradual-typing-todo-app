import pytest

from gradual_todo_app.business.ephemeral_tasks_manager import EphemeralTasksManager


@pytest.fixture()
def manager() -> EphemeralTasksManager:
    return EphemeralTasksManager()
