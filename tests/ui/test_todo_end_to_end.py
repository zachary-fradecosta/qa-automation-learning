import re

import pytest
from playwright.sync_api import expect

from pages.todo_page import TodoPage


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.cross_browser
def test_completed_todo_persists_across_reload_and_filters(todo_app: TodoPage):
    todo_app.add_todos(["Prepare test plan", "Review automation results"])
    expect(todo_app.todo_items).to_have_count(2)
    expect(todo_app.get_todo("Prepare test plan")).to_be_visible()
    expect(todo_app.get_todo("Review automation results")).to_be_visible()

    completed_checkbox = todo_app.complete_todo("Review automation results")
    expect(completed_checkbox).to_be_checked()

    expect(todo_app.todo_count).to_have_text("1 item left")

    todo_app.page.reload()

    completed_checkbox_after_reload = todo_app.get_todo_checkbox("Review automation results")
    expect(completed_checkbox_after_reload).to_be_checked()    
    expect(todo_app.todo_items).to_have_count(2)
    expect(todo_app.get_todo("Prepare test plan")).to_be_visible()
    expect(todo_app.get_todo("Review automation results")).to_be_visible()

    todo_app.open_filter("Completed")
    completed_checkbox_after_filter = todo_app.get_todo_checkbox("Review automation results")
    expect(completed_checkbox_after_filter).to_be_checked()
    expect(todo_app.page).to_have_url(re.compile(r".*#/completed$"))
    expect(todo_app.todo_items).to_have_count(1)
    expect(todo_app.get_todo("Review automation results")).to_be_visible()
    expect(todo_app.get_todo("Prepare test plan")).to_have_count(0)

    todo_app.open_filter("All")
    expect(todo_app.page).to_have_url(re.compile(r".*#/$"))
    expect(todo_app.todo_items).to_have_count(2)
    expect(todo_app.get_todo("Prepare test plan")).to_be_visible()
    expect(todo_app.get_todo("Review automation results")).to_be_visible()

