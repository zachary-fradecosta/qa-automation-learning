import json
import pytest

from pathlib import Path
from playwright.async_api import Browser, Page


@pytest.mark.ui
@pytest.mark.regression
def test_authenticated_storage_state_file_is_created(authenticated_storage_state: Path):
    state_data = json.loads(authenticated_storage_state.read_text(encoding="utf-8"))
    
    assert authenticated_storage_state.exists()
    assert authenticated_storage_state.suffix == ".json"
    assert len(state_data["cookies"]) > 0
    assert len(state_data["origins"]) > 0


@pytest.mark.ui
@pytest.mark.regression
def test_authenticated_state_restores_user_session(browser: Browser, base_url, authenticated_storage_state: Path):
    context = browser.new_context(storage_state=authenticated_storage_state)
    
    try:
        page = context.new_page()
        page.goto(f"{base_url.rstrip('/')}/todomvc/")

        cookies = context.cookies()
        cookies_by_name = {
            cookie["name"]: cookie["value"]
            for cookie in cookies
        }
        assert cookies_by_name.get("qa_session") == "authenticated-user"
        
        local_storage_user = page.evaluate("() => localStorage.getItem('qa_user')")
        assert local_storage_user == "alice"

    finally:
        context.close()


@pytest.mark.ui
@pytest.mark.regression
def test_fresh_context_has_no_authenticated_state(browser: Browser, base_url):
    context = browser.new_context()

    try:
        page = context.new_page()
        page.goto(f"{base_url.rstrip('/')}/todomvc/")

        cookies = context.cookies()
        cookies_by_name = {
            cookie["name"]: cookie["value"]
            for cookie in cookies
        }
        assert cookies_by_name.get("qa_session") is None

        local_storage_user = page.evaluate("() => localStorage.getItem('qa_user')")
        assert local_storage_user is None

    finally:
        context.close()


@pytest.mark.ui
@pytest.mark.regression
def test_authenticated_page_fixture_reuses_saved_state(authenticated_todo_page: Page):
    cookies = authenticated_todo_page.context.cookies()
    cookies_by_name = {
        cookie["name"]: cookie["value"]
        for cookie in cookies
    }
    assert cookies_by_name.get("qa_session") == "authenticated-user"

    local_storage_user = authenticated_todo_page.evaluate("() => localStorage.getItem('qa_user')")
    assert local_storage_user == "alice"


@pytest.mark.ui
@pytest.mark.regression
def test_anonymous_user_does_not_inherit_authenticated_session(browser: Browser, base_url, authenticated_todo_page: Page):
    anonymous_context = browser.new_context()

    try:
        anonymous_page = anonymous_context.new_page()
        anonymous_page.goto(f"{base_url.rstrip('/')}/todomvc/")

        auth_cookies = authenticated_todo_page.context.cookies()
        auth_cookies_by_name = {
            cookie["name"]: cookie["value"] 
            for cookie in auth_cookies
        }
        auth_local_storage_user = authenticated_todo_page.evaluate("() => localStorage.getItem('qa_user')")

        anon_cookies = anonymous_context.cookies()
        anon_cookies_by_name = {
            cookie["name"]: cookie["value"]
            for cookie in anon_cookies
        }
        anon_local_storage_user = anonymous_page.evaluate("() => localStorage.getItem('qa_user')")

        assert auth_cookies_by_name.get("qa_session") == "authenticated-user"
        assert auth_local_storage_user == "alice"
        assert anon_cookies_by_name.get("qa_session") is None
        assert anon_local_storage_user is None

    finally:
        anonymous_context.close()