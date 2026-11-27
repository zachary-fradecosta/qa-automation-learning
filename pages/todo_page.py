from playwright.sync_api import Locator, Page

class TodoPage:
    def __init__(self, page: Page):
        self.page = page
        self.todo_input = page.get_by_placeholder("What needs to be done?")
        self.todo_items = page.get_by_test_id("todo-item")
        self.todo_count = page.get_by_test_id("todo-count")


    def add_todo(self, text: str) -> None:
        self.todo_input.fill(text)
        self.todo_input.press("Enter")

    def get_todo(self, text: str) -> Locator:
        return self.todo_items.filter(has_text=text)

    def complete_todo(self, text: str) -> Locator:
        todo = self.get_todo(text)
        todo_checkbox = todo.get_by_role("checkbox")
        todo_checkbox.check()
        return todo_checkbox

    def clear_completed(self) -> None:
        self.page.get_by_role("button", name="Clear completed", exact=True).click()