import pytest
from playwright.sync_api import Browser, BrowserContext, expect

@pytest.mark.ui
@pytest.mark.regression
def test_pages_in_same_context_share_todo_state(context: BrowserContext, base_url):
    todo_url = f"{base_url.rstrip('/')}/todomvc/"

    first_page = context.new_page()
    first_page.goto(todo_url)

    todo_input = first_page.get_by_placeholder("What needs to be done?")
    todo_input.fill("Shared context task")
    todo_input.press("Enter")

    expect(first_page.get_by_text("Shared context task", exact=True)).to_be_visible()

    second_page = context.new_page()
    second_page.goto(todo_url)

    expect(second_page.get_by_text("Shared context task", exact=True)).to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
def test_separate_contexts_do_not_share_todo_state(browser: Browser, base_url):
    todo_url = f"{base_url.rstrip('/')}/todomvc/"

    context1 = browser.new_context()
    context2 = browser.new_context()

    try:
        page1 = context1.new_page()
        page2 = context2.new_page()

        page1.goto(todo_url)
        todo_input1 = page1.get_by_placeholder("What needs to be done?")
        todo_input1.fill("First context private task")
        todo_input1.press("Enter")
        expect(page1.get_by_text("First context private task", exact=True)).to_be_visible()

        page2.goto(todo_url)
        expect(page2.get_by_text("First context private task", exact=True)).not_to_be_visible()
        
        second_context_todos = page2.get_by_test_id("todo-item")
        expect(second_context_todos).to_have_count(0)

    finally:
        context1.close()
        context2.close()


@pytest.mark.ui
@pytest.mark.regression
def test_cookie_is_isolated_between_contexts(browser: Browser, base_url):
    todo_url = f"{base_url.rstrip('/')}/todomvc/"

    context1 = browser.new_context()
    context2 = browser.new_context()

    try:
        page1 = context1.new_page()
        page2 = context2.new_page()

        page1.goto(todo_url)
        context1.add_cookies([{"name": "qa_session", "value": "context-a", "url": base_url}])

        page2.goto(todo_url)

        cookies1 = context1.cookies()
        cookies2 = context2.cookies()

        cookies1_by_name = {
            cookie["name"]: cookie["value"]
            for cookie in cookies1
        }

        cookies2_by_name = {
            cookie["name"]: cookie["value"]
            for cookie in cookies2
        }

        assert cookies1_by_name.get("qa_session") == "context-a"
        assert "qa_session" not in cookies2_by_name

    finally:
        context1.close()
        context2.close()


@pytest.mark.ui
@pytest.mark.regression
def test_storage_state_restores_todo_data(browser: Browser, base_url):
    todo_url = f"{base_url.rstrip('/')}/todomvc/"

    context = browser.new_context()
    try:
        page = context.new_page()
        page.goto(todo_url)

        todo_input = page.get_by_placeholder("What needs to be done?")
        todo_input.fill("Restored state task")
        todo_input.press("Enter")

        expect(page.get_by_text("Restored state task", exact=True)).to_be_visible()

        storage_state = context.storage_state()
    finally:
        context.close()

    second_context = browser.new_context(storage_state=storage_state)
    try:
        new_page = second_context.new_page()
        new_page.goto(todo_url)
        expect(new_page.get_by_text("Restored state task", exact=True)).to_be_visible()
    finally:
        second_context.close()


@pytest.mark.ui
@pytest.mark.regression
def test_two_users_keep_independent_todo_data(browser: Browser, base_url):
    todo_url = f"{base_url.rstrip('/')}/todomvc/"

    alice_context = browser.new_context()
    bob_context = browser.new_context()

    try:
        alice_page = alice_context.new_page()
        bob_page = bob_context.new_page()

        alice_page.goto(todo_url)
        bob_page.goto(todo_url)

        alice_input = alice_page.get_by_placeholder("What needs to be done?")
        bob_input = bob_page.get_by_placeholder("What needs to be done?")

        alice_input.fill("Alice private task")
        alice_input.press("Enter")

        bob_input.fill("Bob private task")
        bob_input.press("Enter")

        expect(alice_page.get_by_text("Alice private task", exact=True)).to_be_visible()
        expect(alice_page.get_by_text("Bob private task", exact=True)).to_have_count(0)
        expect(bob_page.get_by_text("Bob private task", exact=True)).to_be_visible()
        expect(bob_page.get_by_text("Alice private task", exact=True)).to_have_count(0)

    finally:
        alice_context.close()
        bob_context.close()