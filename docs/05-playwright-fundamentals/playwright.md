# Playwright Fundamentals

## Installation

Install the Playwright Pytest plugin:

```powershell
python -m pip install pytest-playwright
```

Install the Chromium browser:

```powershell
python -m playwright install chromium
```

Check the installed versions:

```powershell
python -m pip show playwright
python -m pip show pytest-playwright
```

## The `page` fixture

The Playwright Pytest plugin provides the `page` fixture automatically:

```python
from playwright.sync_api import Page

def test_example(page: Page):
    page.goto("https://example.com")
```

The fixture opens an isolated browser page for the test.

## Navigation

Navigate to a page with:

```python
page.goto("https://example.com")
```

## Accessible locators

Prefer locators based on the role and accessible name of an element:

```python
heading = page.get_by_role("heading", name="Example Domain")
link = page.get_by_role("link", name="More information")
```

These locators describe how a user or assistive technology identifies the element.

## Web-first assertions

Import Playwright's `expect` function:

```python
from playwright.sync_api import expect
```

Verify that an element is visible:

```python
expect(heading).to_be_visible()
```

Verify that a link is enabled:

```python
expect(link).to_be_enabled()
```

Verify an attribute:

```python
expect(link).to_have_attribute("href", "/documentation")
```

Verify the page URL:

```python
expect(page).to_have_url("https://example.com/documentation")
```

Verify the page title:

```python
expect(page).to_have_title("Example Domain")
```

## Regular expressions

Regular expressions can make assertions less dependent on an exact value:

```python
import re

expect(page).to_have_title(re.compile("Playwright"))
```

They can also be used with locators:

```python
heading = page.get_by_role(
    "heading",
    name=re.compile("Playwright enables reliable web automation"),
)
```

## Automatic waiting

Playwright assertions automatically retry until:

- the expected condition becomes true;
- or the assertion timeout expires.

Avoid fixed waits such as:

```python
time.sleep(5)
```

A fixed wait can be too short on a slow environment or unnecessarily long on a fast environment. It also does not verify that the expected condition has become true.

## Running UI tests

Run every UI test:

```powershell
pytest -m ui -v
```

Run one UI test file:

```powershell
pytest tests/ui/test_playwright_homepage.py -v
```

Run tests with a visible browser:

```powershell
pytest tests/ui/test_playwright_homepage.py --headed -v
```

Run tests on Chromium:

```powershell
pytest tests/ui/test_playwright_homepage.py --browser chromium -v
```

## Key takeaway

A Playwright test reproduces a user interaction in a browser and verifies the resulting UI behavior. Accessible locators and web-first assertions make browser tests clearer and more reliable.


## Form interactions

Fill an input field:

```python
todo_input.fill("Learn Playwright")
```

Send a keyboard key:

```python
todo_input.press("Enter")
```

Verify the current value:

```python
expect(todo_input).to_have_value("Learn Playwright")
```

Verify that the field was cleared:

```python
expect(todo_input).to_have_value("")
```

## Locator collections

A locator can represent multiple matching elements:

```python
todo_items = page.get_by_test_id("todo-item")
```

Verify the number of matching elements:

```python
expect(todo_items).to_have_count(2)
```

## Filtering a locator collection

Filter a collection by its displayed text:

```python
todo_item = todo_items.filter(has_text="Write UI tests")
```

This first identifies all Todo items and then selects the one containing the expected text.

## Locating an element inside another element

Once the correct Todo item has been found, locate its checkbox:

```python
todo_checkbox = todo_item.get_by_role("checkbox")
```

This is more robust and expressive than searching for every checkbox on the page.

## Checkbox interactions

Check a checkbox:

```python
todo_checkbox.check()
```

Verify its state:

```python
expect(todo_checkbox).to_be_checked()
```

## Exact text matching

By default, a text locator may match a longer string containing the expected text.

Use `exact=True` when the complete text must match:

```python
todo_item = page.get_by_text("Learn Playwright", exact=True)
```

## Locator strictness

Playwright generally expects an action locator to resolve to one element.

If a locator matches several elements, Playwright fails instead of silently interacting with an arbitrary element. A collection should therefore be filtered before performing an action on one specific element.

## Key takeaway

A robust UI test first identifies a meaningful element or collection, narrows the locator when necessary, performs a user action, and validates the resulting behavior with a web-first assertion.

## Playwright Pytest fixtures

The Playwright Pytest plugin provides several fixtures:

- `browser`: the browser process used by the tests;
- `context`: an isolated browser profile;
- `page`: a browser tab belonging to an isolated context.

The `page` and `context` fixtures are created for each test. This prevents cookies, sessions, and local storage from leaking between tests.

## Custom UI fixtures

A custom fixture can depend on Playwright's `page` fixture:

```python
import pytest
from playwright.sync_api import Page


TODO_APP_URL = "https://demo.playwright.dev/todomvc/"


@pytest.fixture
def todo_page(page: Page):
    page.goto(TODO_APP_URL)
    return page
```

A test requests the fixture by using its name as a parameter:

```python
def test_todo_page(todo_page: Page):
    pass
```

Fixtures declared in `conftest.py` must not be imported manually. Pytest discovers and injects them automatically.

## Local fixture scope

A fixture placed in:

```text
tests/ui/conftest.py
```

is available to tests located under `tests/ui/`.

This keeps UI-specific fixtures separate from API and unit-test fixtures.

## Technical setup and business actions

Fixtures should centralize stable technical preparation such as:

- opening the application;
- configuring the browser context;
- preparing an environment.

Business actions should normally remain visible inside the test, such as:

- creating a Todo item;
- completing a task;
- submitting a form.

This keeps the tested behavior easy to understand.

## Browser isolation

Each Playwright test receives an isolated browser context:

```text
Browser
├── Context for test A
│   └── Page
└── Context for test B
    └── Page
```

Data created in one test should not affect another test.

## Reloading a page

Reload the current page with:

```python
page.reload()
```

A reload keeps the same browser context. Cookies and local storage therefore remain available during the same test.

After a reload, rebuild the locators used for the final assertions:

```python
page.reload()

todo_items = page.get_by_test_id("todo-item")
todo_item = todo_items.filter(has_text="Persistent UI task")
todo_checkbox = todo_item.get_by_role("checkbox")

expect(todo_checkbox).to_be_checked()
```

## Hash-based routing

Some single-page applications use a URL fragment:

```text
https://example.com/application/#/
```

The fragment is used by client-side routing. A regular expression can accept the application URL with or without that fragment:

```python
expect(page).to_have_url(
    re.compile(r".*/todomvc/(?:#/)?$")
)
```

## Key takeaway

A custom UI fixture removes duplicated technical preparation while Playwright's isolated browser contexts keep tests independent. Reloading a page preserves state inside the current test but that state must not leak into another test.


## Configuring a base URL

The Playwright Pytest plugin supports a configurable base URL through `pytest-base-url`.

Add the application origin to `pytest.ini`:

```ini
[pytest]
base_url = https://demo.playwright.dev
```

Tests and fixtures can then navigate with relative paths:

```python
page.goto("/todomvc/")
```

Playwright resolves the final address:

```text
Base URL: https://demo.playwright.dev
Path:     /todomvc/
Result:   https://demo.playwright.dev/todomvc/
```

## Overriding the environment

Override the configured base URL from the command line:

```powershell
pytest -m ui --base-url https://test.example.com
```

It can also be provided through an environment variable:

```powershell
$env:PYTEST_BASE_URL = "https://test.example.com"
pytest -m ui
```

Remove the PowerShell environment variable after use:

```powershell
Remove-Item Env:PYTEST_BASE_URL
```

The configuration priority is:

```text
--base-url command-line option
        ↓
PYTEST_BASE_URL environment variable
        ↓
base_url from pytest.ini
```

## Inspecting URLs

Use the Python standard library to inspect the different parts of a URL:

```python
from urllib.parse import urlparse


parsed_url = urlparse("https://demo.playwright.dev/todomvc/#/")
```

Available properties include:

```python
parsed_url.scheme
parsed_url.hostname
parsed_url.path
parsed_url.fragment
```

For this URL, the values are:

```text
scheme   = https
hostname = demo.playwright.dev
path     = /todomvc/
fragment = /
```

Prefer `hostname` over `netloc` when validating a domain because `netloc` may also contain a port or authentication information.

## Protecting test environments

A base URL only selects an address. It does not know whether that address represents test, staging, or production.

Use an explicit allowlist:

```python
ALLOWED_UI_HOSTS = {
    "demo.playwright.dev",
}
```

A session-scoped automatic fixture can validate the target before UI tests start:

```python
@pytest.fixture(scope="session", autouse=True)
def validate_ui_environment(base_url):
    parsed_url = urlparse(base_url)

    if parsed_url.hostname not in ALLOWED_UI_HOSTS:
        pytest.fail(
            f"Unsafe UI environment: "
            f"{parsed_url.hostname} is not allowed"
        )
```

Because this fixture does not request `page`, it can reject an unsafe environment before Playwright opens a browser page.

## Automatic fixtures

A fixture marked with `autouse=True` executes even when it is not listed in the test signature:

```python
@pytest.fixture(scope="session", autouse=True)
def validate_environment():
    ...
```

Automatic fixtures should be used carefully because their execution is less visible. They are appropriate for mandatory framework-wide protections that must not be forgotten by individual tests.

## Testing URL resolution

The configured and actual URLs can be compared by component:

```python
configured_url = urlparse(base_url)
current_url = urlparse(todo_page.url)

assert current_url.scheme == configured_url.scheme
assert current_url.hostname == configured_url.hostname
assert current_url.path == "/todomvc/"
```

This avoids fragile comparisons with client-side URL fragments such as `#/`.

## Key takeaway

Separating the base URL from application routes allows the same tests to target different environments. An explicit hostname allowlist prevents a configuration mistake from silently running UI tests against an unsafe environment.


## Testing UI state transitions

A user action can update several parts of an interface:

```text
User action
    ├── Element state
    ├── Displayed collection
    ├── Business counter
    └── Application URL
```

A robust test validates the relevant business consequences rather than checking only that the action was performed.

## Checked and unchecked states

Verify that a checkbox is checked:

```python
expect(todo_checkbox).to_be_checked()
```

Verify that it is not checked:

```python
expect(todo_checkbox).not_to_be_checked()
```

The assertion must target the checkbox locator, not its parent Todo item.

## Business counters

TodoMVC exposes its active-item counter through:

```python
todo_count = page.get_by_test_id("todo-count")
```

Verify its exact business value:

```python
expect(todo_count).to_have_text("1 item left")
```

The counter represents active tasks, not the total number of Todo items.

## Filter navigation

TodoMVC provides accessible filter links:

```python
active_filter = page.get_by_role(
    "link",
    name="Active",
    exact=True,
)

completed_filter = page.get_by_role(
    "link",
    name="Completed",
    exact=True,
)
```

After clicking a filter, verify the client-side route:

```python
expect(page).to_have_url(
    re.compile(r".*#/active$")
)
```

or:

```python
expect(page).to_have_url(
    re.compile(r".*#/completed$")
)
```

## Live locator evaluation

Playwright locators are evaluated when they are used.

A locator created before an interface update can therefore represent the updated DOM afterward:

```python
todo_items = page.get_by_test_id("todo-item")

active_filter.click()

expect(todo_items).to_have_count(1)
```

The locator is not a frozen list of elements.

## Hidden versus absent elements

Verify that an element is not visible:

```python
expect(locator).to_be_hidden()
```

This can pass when the element is either hidden or absent.

Verify that no matching element exists:

```python
expect(locator).to_have_count(0)
```

Use `to_have_count(0)` when the requirement specifically expects an element to be removed from the filtered collection or DOM.

## Verifying targeted deletion

A deletion test should verify both sides of the behavior:

```text
Expected item     → removed
Protected item    → still present
Business counter  → updated
```

Example assertions:

```python
expect(todo_items).to_have_count(1)
expect(todo_to_keep).to_be_visible()
expect(todo_to_remove).to_have_count(0)
expect(todo_count).to_have_text("1 item left")
```

This prevents a test from passing when an action accidentally removes too much data.

## Key takeaway

UI automation should validate coherent business state rather than isolated clicks. Each assertion must target the page, element, control, or collection that actually owns the expected state.


## Page Object Model

A Page Object represents a page or a coherent part of an application.

It wraps a Playwright `Page` and provides a higher-level interface based on business actions:

```text
Test
  ↓
Page Object
  ↓
Playwright Page
  ↓
Web application
```

Page Objects improve maintainability by centralizing locators and reusable interactions.

## Page Object structure

```python
from playwright.sync_api import Locator, Page


class TodoPage:
    def __init__(self, page: Page):
        self.page = page
        self.todo_input = page.get_by_placeholder(
            "What needs to be done?"
        )
        self.todo_items = page.get_by_test_id("todo-item")
        self.todo_count = page.get_by_test_id("todo-count")
```

The constructor receives the Playwright page and creates the reusable locators.

## Business methods

A Page Object method should express a user intention:

```python
def add_todo(self, text: str) -> None:
    self.todo_input.fill(text)
    self.todo_input.press("Enter")
```

Prefer:

```text
add_todo()
complete_todo()
clear_completed()
```

over implementation-oriented names such as:

```text
click_first_button()
find_element_by_css()
```

## Returning locators

A method can return a locator so the test can perform its own assertion:

```python
def get_todo(self, text: str) -> Locator:
    return self.todo_items.filter(has_text=text)
```

A method that performs an action can return the affected control:

```python
def complete_todo(self, text: str) -> Locator:
    todo = self.get_todo(text)
    todo_checkbox = todo.get_by_role("checkbox")

    todo_checkbox.check()

    return todo_checkbox
```

The test can then validate the result:

```python
todo_checkbox = todo_app.complete_todo("Page Object task")
expect(todo_checkbox).to_be_checked()
```

## Separating actions and assertions

For this project:

- Page Objects contain locators and reusable actions;
- tests contain business expectations and assertions.

Example:

```python
todo_app.add_todo("Page Object task")

todo = todo_app.get_todo("Page Object task")
expect(todo).to_be_visible()

todo_checkbox = todo_app.complete_todo("Page Object task")
expect(todo_checkbox).to_be_checked()
```

This keeps the scenario and its expected result visible in the test.

## Injecting a Page Object

A Pytest fixture can build the Page Object from an existing prepared page:

```python
@pytest.fixture
def todo_app(todo_page: Page):
    return TodoPage(todo_page)
```

Fixture dependency chain:

```text
Playwright page
      ↓
todo_page fixture
      ↓
todo_app fixture
      ↓
UI test
```

## Encapsulating conditional controls

Some controls only appear after a specific state transition.

They can still be located inside a Page Object method:

```python
def clear_completed(self) -> None:
    self.page.get_by_role(
        "button",
        name="Clear completed",
        exact=True,
    ).click()
```

The test remains responsible for proving which elements were removed and which elements remain.

## Page Object responsibilities

A Page Object may contain:

- stable locators;
- reusable interactions;
- page-specific navigation;
- methods describing user intentions.

Avoid placing these inside a Page Object:

- Pytest markers;
- test fixtures;
- scenario-specific data;
- complete test scenarios;
- imports from test modules;
- every possible assertion.

## Key takeaway

A Page Object centralizes how the application is manipulated while tests retain responsibility for describing the scenario and proving the expected business result.


## Composing Page Object methods

Page Object methods can reuse other methods instead of duplicating locator and interaction logic.

Example dependency chain:

```text
complete_todo()
    ↓
get_todo_checkbox()
    ↓
get_todo()
    ↓
todo_items
```

Implementation:

```python
def get_todo(self, text: str) -> Locator:
    return self.todo_items.filter(has_text=text)

def get_todo_checkbox(self, text: str) -> Locator:
    todo = self.get_todo(text)
    return todo.get_by_role("checkbox")

def complete_todo(self, text: str) -> Locator:
    todo_checkbox = self.get_todo_checkbox(text)
    todo_checkbox.check()
    return todo_checkbox
```

If the way a Todo item is located changes, the update remains centralized in `get_todo()`.

## Repeating a simple business action

A Page Object can provide a method that repeats an existing action:

```python
def add_todos(self, texts: list[str]) -> None:
    for text in texts:
        self.add_todo(text)
```

This is preferable to duplicating `fill()` and `press()` inside several tests.

Avoid creating methods that hide an entire scenario or use test-specific data.

## Encapsulating filters

A generic Page Object method can open an accessible filter:

```python
def open_filter(self, filter_name: str) -> None:
    self.page.get_by_role(
        "link",
        name=filter_name,
        exact=True,
    ).click()
```

The method performs the action, while the test validates the resulting URL and displayed data.

## Refactoring tests to Page Objects

Before refactoring:

```python
todo_input.fill("Task")
todo_input.press("Enter")
checkbox.check()
active_filter.click()
```

After refactoring:

```python
todo_app.add_todo("Task")
todo_app.complete_todo("Task")
todo_app.open_filter("Active")
```

The assertions should remain visible:

```python
expect(todo_app.page).to_have_url(
    re.compile(r".*#/active$")
)
expect(todo_app.todo_items).to_have_count(1)
```

Refactoring must not remove meaningful business assertions.

## Targeting the correct abstraction level

Apply each assertion to the object that owns the expected state:

```text
Page          → URL
Collection    → number of items
Todo item     → presence and visibility
Checkbox      → completed state
Counter       → active-item value
```

Example:

```python
expect(todo_app.get_todo("Active task")).to_be_visible()

expect(
    todo_app.get_todo("Completed task")
).to_have_count(0)

expect(
    todo_app.get_todo_checkbox("Completed task")
).to_be_checked()
```

Avoid replacing a business assertion with an implementation detail such as a CSS class when a user-facing control exposes the same state.

## Preserving coverage during refactoring

A safe refactoring should preserve:

- the scenario being executed;
- the important business assertions;
- test independence;
- the previous test results.

Run both the targeted tests and the complete suite after an architectural refactoring.

## Key takeaway

A maintainable Page Object is composed of small reusable methods. It reduces technical duplication without hiding the scenario or weakening the business assertions in the tests.


## Debugging Playwright test failures

A failed UI test should provide enough evidence to understand:

- the actions that were executed;
- the locator used by each action;
- the visible state of the page;
- the assertion that failed;
- relevant console and network activity.

## Headed execution

Run a test with a visible browser:

```powershell
pytest tests/ui/test_file.py --headed
```

Slow down Playwright actions for local observation:

```powershell
pytest tests/ui/test_file.py --headed --slowmo 500
```

`slowmo` is a debugging tool. It should not be used to make an unstable test pass.

## Automatic failure artifacts

Configure the Playwright Pytest plugin in `pytest.ini`:

```ini
addopts =
    --tracing=retain-on-failure
    --screenshot=only-on-failure
    --full-page-screenshot
    --output=test-results
```

This configuration:

- retains traces only for failed tests;
- captures screenshots only for failed tests;
- captures the complete page;
- stores artifacts under `test-results`.

## Ignoring artifacts in Git

Add this directory to `.gitignore`:

```gitignore
test-results/
```

Failure artifacts may contain:

- test data;
- internal URLs;
- screenshots of private pages;
- request and response information;
- authentication or session information.

They should not be committed to the repository.

## Finding artifacts

Find trace archives:

```powershell
Get-ChildItem .\test-results -Recurse -Filter "trace.zip"
```

Find screenshots:

```powershell
Get-ChildItem .\test-results -Recurse -Filter "*.png"
```

## Opening Trace Viewer

Open a trace with:

```powershell
playwright show-trace "PATH_TO_TRACE.ZIP"
```

If the executable is unavailable:

```powershell
python -m playwright show-trace "PATH_TO_TRACE.ZIP"
```

## Trace Viewer investigation areas

Useful sections include:

- `Actions`: executed Playwright operations and locators;
- `Before` and `After`: DOM state around an action;
- `Errors`: assertion and action failures;
- `Source`: corresponding test source line;
- `Console`: browser and test messages;
- `Network`: requests, responses, status codes, and timing;
- `Metadata`: browser, viewport, and test information.

## Screenshot versus trace

A screenshot shows one visual state.

A trace provides a timeline containing actions, locators, snapshots, errors, source code, console output, and network activity.

Screenshots are useful evidence, but traces are generally more effective for diagnosing the sequence that caused a failure.

## Application defect versus test defect

A failing automated test does not automatically prove an application defect.

```text
Application defect:
The application behavior differs from a valid business expectation.

Test defect:
The test data, locator, setup, action, or expected result is incorrect.
```

Compare the expected behavior with the actual evidence before classifying the failure.

## Diagnostic report template

```text
Failure:
Expected:
Actual:
Evidence:
Root cause:
Classification:
Resolution:
```

Keep each field concise and evidence-based.

## Key takeaway

Reliable UI automation does not only detect failures. It also produces enough evidence to classify and diagnose them without immediately reproducing the issue locally.


## Cross-browser testing

Playwright supports several browser engines:

```text
chromium → Chromium/Blink
firefox  → Gecko
webkit   → WebKit
```

Install additional browser binaries:

```powershell
python -m playwright install firefox webkit
```

Run tests on one engine:

```powershell
pytest -m ui --browser firefox -v
```

Run a selection on several engines:

```powershell
pytest -m cross_browser `
    --browser chromium `
    --browser firefox `
    --browser webkit `
    -v
```

Specifying `--browser` several times executes each selected test once per browser.

## Cross-browser marker

Register a dedicated marker in `pytest.ini`:

```ini
markers =
    cross_browser: critical UI checks intended for multiple browser engines
```

Apply it only to scenarios that provide meaningful compatibility coverage:

```python
@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.cross_browser
def test_critical_flow(...):
    ...
```

## Browser name fixture

The Playwright Pytest plugin provides the `browser_name` fixture:

```python
def test_supported_browser(browser_name: str):
    assert browser_name in {
        "chromium",
        "firefox",
        "webkit",
    }
```

Avoid building completely different scenarios with large browser-specific conditionals. The same business behavior should normally use the same test code.

## Viewport configuration

Configure a viewport for one test:

```python
@pytest.mark.browser_context_args(
    viewport={"width": 1440, "height": 900}
)
def test_desktop_viewport(todo_app):
    ...
```

Example mobile-sized viewport:

```python
@pytest.mark.browser_context_args(
    viewport={"width": 390, "height": 844}
)
def test_mobile_viewport(todo_app):
    ...
```

Verify the configured size:

```python
assert todo_app.page.viewport_size == {
    "width": 390,
    "height": 844,
}
```

A smaller viewport does not automatically provide complete mobile-device emulation. It does not necessarily change the user agent, touch support, or device scale factor.

## Cross-browser execution cost

Running every test on every browser can significantly increase:

- execution time;
- CI resource usage;
- browser installation time;
- artifact storage;
- failure investigation effort.

A practical strategy can be:

```text
Every commit:
Critical smoke tests on multiple browsers

Regular regression:
Larger UI suite on Chromium

Nightly or pre-release:
Extended UI regression on Chromium, Firefox, and WebKit
```

The exact strategy should depend on product risk, supported browsers, and available CI resources.

## Page Objects and browser engines

Page Objects should normally remain browser-independent:

```python
todo_app.add_todo("Cross-browser task")
todo_checkbox = todo_app.complete_todo(
    "Cross-browser task"
)
```

Avoid placing browser-specific branches inside Page Objects unless they represent a documented and unavoidable compatibility difference.

## Key takeaway

Cross-browser testing should focus on critical user journeys. A small, risk-based browser matrix provides valuable compatibility coverage without multiplying the cost of the entire test suite.


## End-to-end workflow example

A complete UI workflow can combine several previously tested behaviors:

```text
Create test data
      ↓
Change one item's state
      ↓
Verify the business counter
      ↓
Reload the application
      ↓
Verify persistence
      ↓
Apply a filter
      ↓
Verify displayed and absent data
      ↓
Restore the complete list
```

The test should use the Page Object interface:

```python
todo_app.add_todos(todos)
todo_checkbox = todo_app.complete_todo(
    "Review automation results"
)
todo_app.page.reload()
todo_app.open_filter("Completed")
todo_app.open_filter("All")
```

Business assertions remain in the test:

```python
expect(todo_app.todo_items).to_have_count(2)
expect(todo_checkbox).to_be_checked()
expect(todo_app.todo_count).to_have_text("1 item left")
expect(todo_app.page).to_have_url(
    re.compile(r".*#/completed$")
)
```

## UI test execution guide

Run one UI file:

```powershell
pytest tests/ui/test_file.py -v
```

Run all UI tests:

```powershell
pytest -m ui -v
```

Run UI smoke tests:

```powershell
pytest -m "ui and smoke" -v
```

Run the cross-browser selection:

```powershell
pytest -m cross_browser `
    --browser chromium `
    --browser firefox `
    --browser webkit `
    -v
```

Run with a visible browser:

```powershell
pytest tests/ui/test_file.py --headed -v
```

Run with slow motion for local investigation:

```powershell
pytest tests/ui/test_file.py --headed --slowmo 500 -v
```

Run the complete project:

```powershell
pytest -v
```

## UI automation review checklist

Before considering a Playwright test complete, verify:

- the test is independent;
- technical setup is provided by fixtures;
- the environment is authorized;
- locators are accessible and precise;
- Page Object methods are reused;
- assertions target the correct objects;
- asynchronous UI states use Playwright `expect`;
- no fixed sleep is used;
- expected and protected data are both verified;
- failure artifacts are available;
- the appropriate markers are applied;
- targeted and complete suites pass.

## Chapter takeaway

Playwright provides reliable browser automation through isolated contexts, accessible locators, automatically retried assertions, diagnostic artifacts, and cross-browser execution.

A maintainable UI framework also requires clear fixtures, protected environments, reusable Page Objects, business-focused assertions, and a risk-based execution strategy.


