import re

import pytest
from playwright.sync_api import expect

from pages.todo_page import TodoPage
from tests.ui.conftest import todo_page


@pytest.mark.ui
@pytest.mark.regression
def test_ci_artifacts_investigation(todo_app: TodoPage):
    todo_app.add_todos(["created_task", "searched_task"])
    expect(todo_app.get_todo("created_task")).to_be_visible()
    expect(todo_app.get_todo("searched_task")).to_be_visible()

