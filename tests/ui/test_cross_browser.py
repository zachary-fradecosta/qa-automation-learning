import pytest
from playwright.sync_api import expect

from pages.todo_page import TodoPage

@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.cross_browser
def test_critical_todo_flow_runs_on_supported_browser(todo_app: TodoPage, browser_name: str):
    assert browser_name in {"chromium", "firefox", "webkit"}, f"Unsupported browser: {browser_name}"
    
    todo_app.add_todo("Cross-browser task")
    expect(todo_app.get_todo("Cross-browser task")).to_be_visible()
    
    todo_checkbox = todo_app.complete_todo("Cross-browser task")
    expect(todo_checkbox).to_be_checked()

    expect(todo_app.todo_count).to_have_text("0 items left")


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.cross_browser
@pytest.mark.browser_context_args(
    viewport={"width": 1440, "height": 900}
)
def test_todo_app_works_with_desktop_viewport(todo_app: TodoPage):
    assert todo_app.page.viewport_size == {"width": 1440, "height": 900}

    todo_app.add_todo("Desktop viewport task")
    expect(todo_app.get_todo("Desktop viewport task")).to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.cross_browser
@pytest.mark.browser_context_args(
    viewport={"width": 390, "height": 844}
)
def test_todo_app_works_with_mobile_viewport(todo_app: TodoPage):
    assert todo_app.page.viewport_size == {"width": 390, "height": 844}

    expect(todo_app.todo_input).to_be_visible()
    expect(todo_app.todo_input).to_be_enabled()

    todo_app.add_todo("Mobile viewport task")
    expect(todo_app.get_todo("Mobile viewport task")).to_be_visible()