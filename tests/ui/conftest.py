import pytest
from playwright.sync_api import Page, Browser
from urllib.parse import urlparse
from pages.todo_page import TodoPage


ALLOWED_UI_HOSTS = {"demo.playwright.dev"}

@pytest.fixture
def todo_page(page: Page):
    page.goto("/todomvc/")
    return page

@pytest.fixture(scope="session", autouse=True)
def validate_ui_environment(base_url):
    parsed_url = urlparse(base_url)
    if parsed_url.hostname not in ALLOWED_UI_HOSTS:
        pytest.fail(f"Unsafe UI environment: {parsed_url.hostname} is not allowed")

@pytest.fixture
def todo_app(todo_page: Page):
    return TodoPage(todo_page)

@pytest.fixture(scope="session")
def authenticated_storage_state(browser: Browser, base_url, tmp_path_factory):
    auth_directory = tmp_path_factory.mktemp("auth")
    state_path = auth_directory / "user.json"
    context = browser.new_context()
   
    try:
        todo_url = f"{base_url.rstrip('/')}/todomvc/"
        page = context.new_page()
        page.goto(todo_url)
        context.add_cookies([
            {
                "name": "qa_session",
                "value": "authenticated-user",
                "url": base_url,
            }
        ])

        page.evaluate(
            "(value) => localStorage.setItem('qa_user', value)",
            "alice",
        )

        context.storage_state(path=state_path)
    
    finally:
        context.close()
    
    return state_path

@pytest.fixture
def authenticated_todo_page(browser: Browser, base_url, authenticated_storage_state):
    context = browser.new_context(storage_state=authenticated_storage_state)
    
    try:
        page = context.new_page()
        page.goto(f"{base_url.rstrip('/')}/todomvc/")
        yield page
    
    finally:
        context.close()