import pytest
from playwright.sync_api import expect

from pages.todo_page import TodoPage


@pytest.mark.ui
@pytest.mark.regression
def test_todo_page_object_can_create_and_complete_todo(todo_app: TodoPage):
    todo_app.add_todo("Page Object task")

    todo = todo_app.get_todo("Page Object task")
    expect(todo).to_be_visible()
    
    todo_checkbox = todo_app.complete_todo("Page Object task")
    expect(todo_checkbox).to_be_checked()

    expect(todo_app.todo_count).to_have_text("0 items left")


@pytest.mark.ui
@pytest.mark.regression
def test_todo_page_object_clears_only_completed_todos(todo_app: TodoPage):
    todo_app.add_todo("Task to keep")
    todo_app.add_todo("Task to remove")

    todo_app.complete_todo("Task to remove")
    todo_app.clear_completed()

    expect(todo_app.todo_items).to_have_count(1)
    expect(todo_app.get_todo("Task to keep")).to_be_visible()
    expect(todo_app.get_todo("Task to remove")).to_have_count(0)