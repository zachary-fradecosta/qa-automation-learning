## 📓 Learning Journal

### Day 1 — Python Fundamentals

#### What I learned

- Worked with variables, basic data types, booleans, lists and dictionaries.
- Used loops and conditions to process user data.
- Created simple functions to organize Python logic.
- Started manipulating a realistic list of users for QA scenarios.

#### Key takeaway

Python fundamentals are the foundation of test automation. Test data is often represented with lists and dictionaries, so being able to read and manipulate them is essential.

---

### Day 2 — Functions and User Filtering

#### What I learned

- Created reusable functions to filter active users.
- Searched for users by username.
- Filtered users by role.
- Validated required user fields such as username and password.
- Created eligibility logic based on multiple business rules.
- Calculated user statistics.

#### Key takeaway

A QA Automation Engineer must translate business rules into clear and reusable functions that can later be covered by automated tests.

---

### Day 3 — JSON and Test Data

#### What I learned

- Loaded user data from a JSON file.
- Separated test data from Python logic.
- Created a reusable function to load JSON files.
- Identified users with missing passwords.

#### Key takeaway

Keeping test data outside the code makes tests easier to read, update and maintain.

---

### Day 4 — Python Modules and Project Architecture

#### What I learned

- Created reusable Python modules.
- Organized the project into packages.
- Imported functions instead of duplicating code.
- Separated test data, reusable logic and execution scripts.
- Understood how Python resolves imports.
- Troubleshot `ModuleNotFoundError` and `FileNotFoundError`.

#### Key takeaway

Reusable functions should exist in one location and be imported wherever they are needed. Separating responsibilities makes a test automation project easier to maintain.

---

### Day 5 — Python Assertions and First Unit Tests

#### What I learned

- Used Python assertions to verify expected behavior.
- Wrote first unit tests for user helper functions.
- Practiced the Arrange, Act and Assert structure.
- Tested valid and invalid user data.
- Tested expected and unexpected user search results.

#### Key takeaway

An assertion turns an expected business behavior into a verifiable automated check. A good test protects the expected behavior against regressions.

---

### Day 6 — Test Consolidation & Transition to Pytest

#### What I learned

- Consolidated the use of Python `assert` statements for testing.
- Practiced the **Arrange → Act → Assert (AAA)** testing pattern.
- Learned why tests should be independent from each other.
- Practiced testing both expected and edge-case behaviors.
- Learned how automated tests can detect regressions after code changes.
- Practiced deliberately breaking code to verify that tests correctly detect failures.
- Prepared the project for the transition to Pytest.

#### Key takeaway

Good automated tests do more than verify that the code works. They protect expected behavior and help detect regressions when the code or test data changes.


---

### Day 7 — Pytest Fundamentals

#### What I learned

- Installed and configured Pytest.
- Learned how Pytest discovers and executes tests automatically.
- Replaced manual test execution with Pytest.
- Learned how to interpret passed and failed tests.
- Practiced writing independent test cases.
- Learned how to execute individual tests with Pytest.

#### Key takeaway

Pytest automates the execution of test functions and provides a clear report when an assertion fails. Automated tests allow regressions to be detected without manually checking the application.

---

### Day 8 — Pytest Fixtures and Parametrization

#### What I learned

- Understood how Pytest fixtures prepare reusable test data.
- Used a shared fixture to load users from a JSON file.
- Learned how Pytest injects fixtures into tests.
- Used parametrization to run the same test with multiple data sets.
- Removed duplicate test cases while preserving test coverage.

#### Key takeaway

Fixtures prepare reusable test context, while parametrization executes the same behavior with multiple scenarios. Both techniques make an automated test suite more readable and maintainable.

---

### Day 9 — Pytest Markers

#### What I learned

- Created a `pytest.ini` configuration file.
- Declared custom Pytest markers.
- Categorized tests as `smoke` and `regression`.
- Executed selected test groups with `pytest -m`.
- Combined and excluded markers using Pytest expressions.

#### Key takeaway

Markers organize a test suite according to testing goals. They allow critical smoke checks and broader regression checks to run independently in local development or CI/CD pipelines.

---

### Day 10 — Robust Assertions

#### What I learned

- Used `all()` to validate a rule for every returned item.
- Distinguished fixed test-data expectations from business rules.
- Added meaningful assertion messages.
- Strengthened tests for active and eligible users.

#### Key takeaway

A robust test verifies business behavior rather than duplicating the implementation. Multiple assertions are appropriate when they validate different aspects of one behavior.

---

### Day 11 — Negative Scenarios and Edge Cases

#### What I learned

- Created tests for situations where no result is expected.
- Tested an empty user list.
- Verified that no eligible users are returned when all users fail the eligibility rules.
- Used local test data for test-specific scenarios.

#### Key takeaway

Negative tests verify that the application handles invalid, empty or non-matching data correctly. They are essential for preventing regressions in edge cases.

---

### Day 12 — Test Data Factories

#### What I learned

- Created a reusable `user_factory` fixture.
- Generated custom user data directly inside a test.
- Used a factory fixture to avoid repeating user dictionary structures.
- Distinguished fixed JSON data from flexible test-specific data.
- Learned that Pytest only discovers fixtures after the fixture file is saved.

#### Key takeaway

A factory fixture creates flexible and readable test data. It is useful when several scenarios need similar objects with different values.

---

### Day 13 — API Testing Fundamentals

#### What I learned

- Installed and used the `requests` library.
- Sent a `GET` request to a public API endpoint.
- Read HTTP status codes.
- Converted an API JSON response into a Python dictionary.
- Created a first API test with Pytest.
- Configured Python to use system certificates for HTTPS requests.

#### Key takeaway

API testing verifies the contract between a client and a service. A reliable API test checks the HTTP response and the expected JSON data.

---

### Day 14 — API Error Responses and API Markers

#### What I learned

- Added an `api` marker to categorize API tests.
- Executed only API tests with `pytest -m api`.
- Tested a successful API response with HTTP `200`.
- Tested an unknown API resource with HTTP `404`.
- Distinguished an expected client error from an unexpected server error.

#### Key takeaway

An HTTP error response can be an expected API behavior. A test should validate the response code defined by the API contract, such as `404` for a resource that does not exist.

---

### Day 15 — API Response Payload Validation

#### What I learned

- Verified that an API response returns the expected Python type.
- Checked mandatory fields in a JSON response.
- Validated field types such as `int` and `str`.
- Tested a list endpoint and verified the contract of every returned user.
- Distinguished fixed data expectations from rules that may evolve.

#### Key takeaway

A successful HTTP status code is not enough. API tests should also verify the structure, required fields and data types defined by the API contract.

---

### Day 16 — API POST Requests

#### What I learned

- Used `POST` to send JSON data to an API.
- Created a request payload with `title`, `body` and `userId`.
- Verified the `201 Created` response status.
- Checked that the API response contains the submitted data.
- Verified that the API creates an integer identifier.
- Understood the difference between a simulated creation and persistent data creation.

#### Key takeaway

A POST API test validates both the creation status and the response contract. The returned payload should contain the expected submitted values and a created resource identifier.

---

### Day 17 — API PUT and PATCH Requests

#### What I learned

- Used `PUT` to replace a complete API resource.
- Used `PATCH` to update only one field of a resource.
- Verified `200 OK` responses for update requests.
- Tested that an updated response contains the expected payload values.
- Understood why a partial update should use `PATCH` instead of an incomplete `PUT` request.

#### Key takeaway

PUT represents a full replacement of a resource, while PATCH updates only selected fields. Choosing the correct HTTP method protects data from unintended changes.

---

### Day 18 — API DELETE Requests

#### What I learned

- Used the `DELETE` HTTP method to request resource deletion.
- Created a DELETE request with `requests.delete()`.
- Learned that a successful deletion response can vary depending on the API contract.
- Validated the JSONPlaceholder DELETE response: `200 OK` and an empty JSON object.
- Added clear assertion messages to make API failures easier to diagnose.
- Executed the API test suite separately with the `api` marker.

#### Key takeaway

A successful DELETE request does not always return the same status code or response body. API tests must validate the documented contract of the API being tested.

---

### Day 19 — Reusable API Test Configuration

#### What I learned

- Used a Pytest fixture to centralize the API base URL.
- Built API URLs dynamically with f-strings.
- Removed duplicated API URLs from test files.
- Created a reusable POST payload fixture.
- Separated API configuration, test data, requests, and assertions.
- Verified the API suite independently and the complete test suite.

#### Key takeaway

Centralizing API configuration makes automated tests easier to maintain and safer to run across different environments.

---

### Day 20 — Reusable HTTP Sessions

#### What I learned

- Created a reusable `requests.Session()` fixture.
- Used `yield` in a Pytest fixture to prepare and clean up a resource.
- Closed the HTTP session with `session.close()` after each test.
- Replaced direct Requests calls with session methods.
- Applied the shared session to GET, POST, PUT, PATCH, and DELETE tests.
- Understood that an HTTP session does not select the target environment.

#### Key takeaway

A reusable HTTP session centralizes request configuration and prepares an API test suite for future authentication, headers, cookies, and shared connection settings.

---

### Day 21 — HTTP Headers and JSON API Contracts

#### What I learned

- Distinguished request headers from response headers.
- Configured the shared API session to request JSON responses.
- Used the `Accept` request header.
- Validated the `Content-Type` response header.
- Learned why `startswith("application/json")` is safer than an exact comparison.
- Verified HTTP headers in GET and POST API tests.

#### Key takeaway

HTTP status codes alone are not enough to validate an API response. A reliable API test also checks that the response format matches the expected contract.

---

### Day 22 — Safe API Environment Configuration

#### What I learned

- Created a dedicated API configuration module.
- Used `os.getenv()` to read the `QA_ENV` environment variable.
- Configured `test` as the safe default environment.
- Used a dictionary as a whitelist of approved environments.
- Raised a `ValueError` for an invalid environment.
- Used `monkeypatch` to test environment variables safely.
- Removed the hardcoded API URL from `conftest.py`.

#### Key takeaway

API tests should target only approved environments. A whitelist and an explicit error for unknown environments reduce the risk of running write requests against the wrong system.

---

### Day 23 — Mock API Testing

#### What I learned

- Created a reusable API client function.
- Learned the difference between live API tests and mocked API tests.
- Used the `requests_mock` Pytest fixture.
- Simulated HTTP `200`, `404`, and `500` responses.
- Tested API client behavior without calling an external API.
- Understood why mocked tests and live API tests are complementary.

#### Key takeaway

Mocked API tests are fast, deterministic, and useful for testing error scenarios. They cannot fully replace live API tests because they do not verify the real external service.

---

### Day 24 — HTTP Error Handling in the API Client

#### What I learned

- Used `response.raise_for_status()` in an API client.
- Changed the API client contract to return JSON data only for successful responses.
- Tested `404 Not Found` as an `HTTPError`.
- Tested `500 Internal Server Error` as an `HTTPError`.
- Verified the HTTP status attached to an exception.
- Understood why `None` is not precise enough for every API failure.

#### Key takeaway

An API client should return valid data for successful responses and raise explicit exceptions for HTTP failures. This prevents errors from being treated as valid business data.

---

### Day 25 — Configurable Timeouts and Network Failures

#### What I learned

- Added a configurable timeout to an API client function.
- Preserved a default timeout for existing client calls.
- Verified default and custom timeout values with `requests_mock`.
- Distinguished HTTP errors from network errors.
- Simulated `Timeout` and `ConnectionError` exceptions.
- Tested network failures without waiting for a real incident.

#### Key takeaway

An HTTP error means that a server returned an error response, while a timeout or connection error means that the client could not receive a usable response. These failures must remain distinguishable.


---

### Day 26 — API Query Parameters and Filtered Collections

#### What I learned

- Distinguished path parameters from query parameters.
- Used the Requests `params` argument to build a query string.
- Created an API client function to retrieve posts by user ID.
- Verified the query parameter actually sent by the client.
- Used `all()` to validate every item in a filtered collection.
- Distinguished an empty collection from a missing individual resource.

#### Key takeaway

A collection test must verify both the returned data and the filter sent in the request. A successful filtered request can legitimately return an empty list.

---

### Day 27 — API Pagination and Boundary Validation

#### What I learned

- Implemented pagination using `_page` and `_per_page` query parameters.
- Tested intermediate and partial final pages with mocked API responses.
- Verified the query parameters actually sent by the API client.
- Added client-side validation for page numbers and page sizes.
- Used parametrized tests to cover valid and invalid boundary values.
- Verified that invalid input is rejected before any HTTP request is sent.

#### Key takeaway

Pagination tests must distinguish the maximum page size from the actual number of returned items. A final page may contain fewer items without indicating an API defect. Validating pagination inputs before sending a request also prevents unnecessary and invalid network calls.

---

### Day 28 — Bearer Token Authentication

#### What I learned

- Added an authenticated API client method using a Bearer token.
- Sent an `Authorization` header with an API request.
- Inspected the headers actually sent by the client.
- Tested a successful authenticated response with `requests-mock`.
- Tested `401 Unauthorized` for an invalid token.
- Tested `403 Forbidden` for an authenticated user without sufficient permissions.
- Used fictional tokens to avoid exposing sensitive credentials.

#### Key takeaway

Authentication determines who the caller is, while authorization determines what the caller is allowed to do. A `401` response represents missing or invalid authentication, whereas a `403` response represents insufficient permissions for an authenticated caller.

---

### Day 29 — JSON Schema Validation

#### What I learned

- Created a reusable JSON Schema for an API profile response.
- Declared required properties and their expected JSON types.
- Rejected unexpected response properties with `additionalProperties`.
- Validated a successful API response with `jsonschema`.
- Tested missing required fields and invalid property types.
- Inspected `ValidationError.validator` to identify the broken contract rule.
- Learned that a successful HTTP status does not guarantee a valid response body.

#### Key takeaway

HTTP status validation and response contract validation cover different risks. An API can return `200 OK` while omitting a required field, changing a field type, or exposing an unexpected property. JSON Schema provides a reusable and centralized way to detect these contract regressions.

---

### Day 30 — Reusable API Client Class

#### What I learned

- Created a reusable `APIClient` class.
- Stored the HTTP session, base URL, and default timeout in an object.
- Centralized API URL construction.
- Normalized slashes between base URLs and endpoint paths.
- Created a generic `get()` method.
- Forwarded query parameters and headers to Requests.
- Supported default and request-specific timeouts.
- Tested successful responses, query parameters, timeouts, and HTTP errors.
- Preserved the existing functional API client methods during the refactoring.

#### Key takeaway

A reusable API client centralizes shared HTTP behavior and prevents every endpoint function from rebuilding URLs, forwarding configuration, and handling errors independently. Refactoring should remain progressive so that existing tests continue to protect the current behavior.


---

### Day 31 — API Client Fixture and Resource Methods

#### What I learned

- Created a shared `api_client` Pytest fixture.
- Injected an initialized API client directly into tests.
- Learned that fixtures from `conftest.py` must not be imported manually.
- Added specialized methods to the `APIClient` class.
- Reused the generic `get()` method instead of duplicating HTTP logic.
- Added methods for users, filtered posts, and authenticated profiles.
- Tested response data, query parameters, authorization headers, and HTTP errors.
- Continued migrating the API architecture without removing the existing functions.

#### Key takeaway

The generic client manages HTTP behavior, while specialized methods express business intent. Pytest fixtures centralize object creation and inject configured dependencies into tests without manual imports or repeated setup.

---

### Day 32 — API Architecture Chapter Review

#### What I practiced

- Migrated an existing schema test to the shared `api_client` fixture.
- Reviewed the complete request flow through the API framework.
- Reviewed HTTP methods, status codes, query parameters, sessions, and fixtures.
- Reviewed API mocking, network errors, timeouts, and pagination.
- Reviewed Bearer token authentication and authorization errors.
- Reviewed JSON Schema validation.
- Reviewed the separation between generic HTTP methods and specialized resource methods.

#### Chapter assessment

- QCM score: **14/15 — 93%**
- Chapter status: **Completed**
- Tests: **61 passed**
- API tests selected: **50**

#### Strengths

- HTTP methods and status codes
- Pytest fixtures and dependency injection
- API mocking
- HTTP and network error handling
- Pagination and query parameters
- JSON Schema validation
- Reusable API client architecture

#### Point to consolidate

Real credentials must be supplied through protected environment variables or CI secrets. They must never be committed to Git or exposed in documentation and logs.

#### Key takeaway

A maintainable API automation framework separates configuration, HTTP transport, resource-specific behavior, response contracts, and tests. Each layer has one responsibility and can be tested independently.

---

### Day 33 — First Playwright UI Tests

#### What I learned

- Installed Playwright and its Pytest plugin.
- Installed Chromium for browser automation.
- Used the Playwright `page` fixture.
- Navigated to a web page with `page.goto()`.
- Located elements by accessible role and name.
- Used web-first assertions to validate titles, headings, links, attributes, and URLs.
- Automated a user journey by clicking a link and validating the destination page.
- Learned why Playwright assertions are more reliable than fixed waits.

#### Key takeaway

Playwright can reproduce user interactions in a real browser and validate the resulting interface. Its accessible locators and automatically retried assertions make UI tests more reliable than scripts based on fixed waiting times.


---

### Day 34 — Playwright Locators and UI Interactions

#### What I learned

- Centralized the TodoMVC application URL in the test module.
- Located elements by accessible role, placeholder, text, and test ID.
- Used `fill()` to enter text into an input field.
- Used `press("Enter")` to reproduce a keyboard interaction.
- Verified input values with Playwright assertions.
- Created and validated multiple Todo items.
- Used locator collections and `to_have_count()`.
- Filtered a locator collection to target one specific item.
- Located and checked a checkbox inside a Todo item.
- Learned why precise locators are important when several elements match.

#### Key takeaway

A Playwright locator can represent either one element or a collection. Before interacting with one element from a collection, the locator should be narrowed using meaningful information such as visible text.

---

### Day 35 — Playwright Fixtures and Test Isolation

#### What I learned

- Created a UI-specific `conftest.py`.
- Built a custom `todo_page` fixture from Playwright's `page` fixture.
- Learned that fixtures from `conftest.py` must not be imported manually.
- Centralized TodoMVC navigation outside the test functions.
- Refactored UI tests to receive a prepared page.
- Kept business actions visible inside each test.
- Verified that every test starts with an isolated browser context.
- Learned how hash-based routing changes the visible page URL.
- Used `reload()` to verify local-storage persistence.
- Rebuilt locators after reloading the page.

#### Key takeaway

Playwright creates an isolated browser context for each test. Custom fixtures can centralize technical setup without hiding the business behavior being tested.

---

### Day 36 — UI Base URL and Environment Safety

#### What I learned

- Configured the Playwright base URL in `pytest.ini`.
- Replaced absolute navigation URLs with relative application paths.
- Used the `base_url` fixture provided by the Pytest plugin.
- Learned how command-line options and environment variables can override the configured URL.
- Parsed URLs with Python's `urlparse()`.
- Validated URL schemes, hostnames, paths, and fragments separately.
- Added an explicit allowlist of authorized UI environments.
- Created a session-scoped automatic fixture.
- Blocked unsafe environments before browser navigation.
- Verified that the complete test suite still passes.

#### Key takeaway

A configurable base URL makes UI tests reusable across environments, but configuration alone is not a safety mechanism. An explicit hostname allowlist protects the framework from accidentally targeting an unauthorized environment.

---

### Day 37 — UI State Transitions and Todo Filters

#### What I learned

- Tested UI behavior across several related states.
- Verified checked and unchecked checkbox states.
- Validated the TodoMVC active-item counter.
- Used accessible links to apply Active and Completed filters.
- Verified client-side URL fragments after filter navigation.
- Learned that Playwright locators are evaluated against the current DOM.
- Distinguished hidden elements from absent elements.
- Used `to_have_count(0)` to prove that a filtered item was absent.
- Verified that Clear completed removes only completed tasks.
- Added non-regression assertions for data that must remain present.

#### Key takeaway

A robust UI test validates the complete business result of an action. It checks the correct control state, displayed data, counter, and route while also protecting unaffected data from regression.

---

### Day 38 — First Playwright Page Object Model

#### What I learned

- Created a dedicated `TodoPage` class.
- Wrapped a Playwright `Page` inside a Page Object.
- Centralized TodoMVC locators in one constructor.
- Created reusable business methods such as `add_todo()`, `get_todo()`, `complete_todo()`, and `clear_completed()`.
- Returned locators from Page Object methods for test assertions.
- Separated UI actions from business expectations.
- Created a `todo_app` fixture that injects the Page Object.
- Wrote UI tests without direct Playwright locators.
- Learned why method and variable names must match their functional purpose.
- Verified that the complete suite still passes after the architectural change.

#### Key takeaway

The Page Object Model provides a reusable business interface over Playwright. Locators and interactions are centralized, while tests remain responsible for expressing scenarios and validating expected behavior.

---

### Day 39 — Page Object Composition and Test Refactoring

#### What I learned

- Composed Page Object methods from smaller reusable methods.
- Added `add_todos()` without duplicating form interactions.
- Centralized checkbox retrieval with `get_todo_checkbox()`.
- Refactored `complete_todo()` to reuse the checkbox method.
- Encapsulated filter navigation with `open_filter()`.
- Migrated existing Active and Completed filter tests to `TodoPage`.
- Preserved the original business assertions during refactoring.
- Removed direct Playwright locators from migrated tests.
- Added coverage for returning from Active to the All filter.
- Learned to target assertions at the correct abstraction level.

#### Key takeaway

Page Object methods should compose reusable actions and locators. Refactoring is successful only when it reduces technical duplication without hiding the scenario or reducing test coverage.

---

### Day 40 — Playwright Failure Artifacts and Debugging

#### What I learned

- Configured screenshots and traces for failed Playwright tests.
- Used `retain-on-failure` to avoid storing artifacts for successful tests.
- Stored temporary artifacts in `test-results`.
- Excluded potentially sensitive artifacts from Git.
- Created a controlled UI test failure.
- Opened and inspected a Playwright trace.
- Reviewed actions, locators, snapshots, source code, errors, and network activity.
- Used a screenshot to confirm the visible application state.
- Distinguished an application defect from a test defect.
- Wrote a concise evidence-based diagnostic report.
- Removed the temporary diagnostic test after the investigation.

#### Key takeaway

A failed test is only the beginning of the investigation. Screenshots and traces provide the evidence required to understand what happened, classify the failure, and choose the correct resolution.

---

### Day 41 — Cross-Browser and Viewport Testing

#### What I learned

- Installed Firefox and WebKit for Playwright.
- Created a dedicated `cross_browser` marker.
- Used the `browser_name` fixture.
- Executed one test implementation across Chromium, Firefox, and WebKit.
- Learned the difference between an action method returning `None` and a method returning a Locator.
- Configured browser context viewports per test.
- Tested TodoMVC with desktop and mobile-sized viewports.
- Reused the same Page Object on every browser engine.
- Built a small cross-browser smoke matrix.
- Learned why running the complete suite on every browser can be unnecessarily expensive.

#### Key takeaway

Cross-browser testing should be risk-based. Critical workflows can run on several browser engines while the larger regression suite runs more frequently on one primary engine.

---

### Day 42 — Playwright Chapter Consolidation

#### What I practiced

- Built a complete end-to-end TodoMVC workflow.
- Created several test records through the Page Object.
- Changed and validated a Todo item's state.
- Verified business counters.
- Reloaded the page and validated local-storage persistence.
- Rebuilt locators after page state transitions.
- Validated Completed and All filters.
- Executed the scenario on Chromium, Firefox, and WebKit.
- Completed the Playwright Fundamentals QCM with a score of 13/15.
- Ran the complete project suite with 85 passing tests.

#### Chapter assessment

- Practical mission: Passed
- Cross-browser execution: 3/3 passed
- QCM score: 13/15
- Final project suite: 85 passed
- Chapter status: Completed

#### Key takeaway

Reliable UI automation is not only about reproducing clicks. It requires isolated tests, robust locators, reusable architecture, business-focused assertions, protected environments, diagnostic evidence, and a risk-based cross-browser strategy.

---

### Day 43 — First GitHub Actions CI Workflow

#### What I learned

- Learned the difference between Continuous Integration and Continuous Delivery.
- Learned how GitHub Actions workflows are structured with events, jobs, runners, and steps.
- Configured a workflow for pushes and pull requests targeting the main branch.
- Added support for manual workflow execution.
- Configured an Ubuntu runner with Python 3.13.
- Installed project dependencies from `requirements.txt`.
- Executed non-UI tests automatically with Pytest.
- Added a job-level timeout to prevent blocked CI executions.

#### Validation

GitHub Actions successfully executed the automated non-UI test suite:

- 61 tests passed.
- 24 UI tests were deselected.
- The workflow completed successfully on an Ubuntu runner.

#### Key takeaway

Continuous Integration provides independent and repeatable evidence that the project works outside the developer's local environment. A successful local test execution is useful, but a successful CI execution proves that the project can be rebuilt and validated automatically.

---

### Day 44 — Running Playwright Tests in GitHub Actions

#### What I learned

- Separated Python and API tests from Playwright UI tests in the CI workflow.
- Learned that each GitHub Actions job runs on an independent runner.
- Installed Chromium and its Linux dependencies inside the UI job.
- Executed Playwright tests in headless mode with Pytest.
- Used `needs` to run UI tests only after the non-UI test job succeeds.
- Learned the difference between installing the Playwright Python package and installing browser binaries.
- Diagnosed a compatibility issue between an older Playwright version and Ubuntu 26.04.
- Replaced `ubuntu-latest` with a pinned Ubuntu 24.04 runner for reproducible CI execution.

#### Validation

The complete automated test suite was successfully executed in GitHub Actions:

- Python and API tests passed.
- Playwright UI tests passed on Chromium.
- The UI job started only after the non-UI job completed successfully.

#### Key takeaway

A CI failure does not always indicate a defect in the application or test code. Runner operating systems, tool versions, browser binaries, and system dependencies are also part of the test environment. Pinning important environment versions makes CI executions more reproducible.

---

### Day 45 — Preserving Playwright Failure Artifacts

#### What I learned

- Learned that files created on a GitHub-hosted runner are temporary.
- Learned the difference between a CI artifact and a dependency cache.
- Added conditional artifact upload with `actions/upload-artifact`.
- Used `failure()` to execute an upload step after a failed Playwright test.
- Configured a seven-day artifact retention period.
- Prevented missing artifact files from hiding the original CI failure.
- Created a controlled UI test failure on a dedicated branch.
- Downloaded and analyzed a Playwright trace generated in CI.
- Distinguished an `AssertionError` from the QA classification `Test defect`.
- Corrected the existing Pull Request without creating a new one.

#### Validation

A controlled Playwright failure produced a downloadable GitHub Actions artifact containing the test evidence.

After correcting the assertion:

- the existing Pull Request was updated;
- the complete CI workflow passed;
- no failure artifact was generated;
- no merge conflict was detected.

#### Key takeaway

A CI failure is easier to investigate when its evidence survives the temporary runner. Traces, screenshots, logs, and call details make it possible to classify a failure before attempting to reproduce it locally.

---

### Day 46 — CI Caching, Permissions, and Concurrency

#### What I learned

- Enabled the built-in pip cache provided by `actions/setup-python`.
- Used `requirements.txt` to determine when the dependency cache must be invalidated.
- Learned that the pip cache stores downloaded packages rather than an installed Python environment.
- Kept dependency installation commands because every runner starts with a new environment.
- Applied read-only repository permissions to the workflow.
- Created a concurrency group based on the workflow name and Git reference.
- Automatically cancelled obsolete workflow runs when a newer run started for the same branch.

#### Validation

- GitHub Actions successfully restored the pip dependency cache.
- An obsolete workflow run was cancelled after 12 seconds.
- GitHub reported that a higher-priority run existed for the same concurrency group.
- The replacement workflow completed successfully in 1 minute and 20 seconds.
- Python and API tests completed successfully.
- Playwright UI tests completed successfully.

#### Key takeaway

A CI pipeline should not only execute tests correctly. It should also use resources efficiently, restrict its permissions, invalidate stale caches, and stop validating commits that are no longer relevant.

---

### Day 47 — Python Compatibility Matrix

#### What I learned

- Created a GitHub Actions matrix for Python 3.11, 3.12, and 3.13.
- Used a matrix variable to configure `actions/setup-python`.
- Added dynamic job names containing the active Python version.
- Displayed the interpreter version used by each runner.
- Used `fail-fast: false` to preserve every compatibility result.
- Limited the matrix to two simultaneous runners.
- Learned that a dependent job waits for every required matrix variation.
- Kept Playwright validation on one controlled Python and browser configuration.
- Learned how multiple matrix dimensions can create an excessive number of CI jobs.

#### Validation

- 61 Python and API tests passed on Python 3.11.
- 61 Python and API tests passed on Python 3.12.
- 61 Python and API tests passed on Python 3.13.
- 24 Playwright UI tests passed on Chromium.
- The temporary artifact investigation test was removed.
- The project contains 85 unique passing tests.

#### Key takeaway

A CI matrix provides automated compatibility evidence without duplicating workflow steps. Matrix dimensions should be selected according to product support requirements and risk because combining every version, operating system, and browser can create an unnecessarily expensive pipeline.

---

### Day 48 — Pull Request Quality Gates

#### What I learned

- Learned that a successful CI workflow does not automatically protect a branch.
- Created an active GitHub ruleset targeting the default branch.
- Required all changes to `main` to use a Pull Request.
- Configured the three Python matrix jobs as required status checks.
- Configured the Playwright UI job as a required status check.
- Required Pull Request branches to be up to date before merging.
- Blocked branch deletion and force pushes.
- Applied the ruleset without bypass actors.
- Diagnosed and removed an obsolete required status check.
- Learned that workflow dependencies and required status checks have different responsibilities.

#### Validation

- The Pull Request merge button was blocked while required checks were pending.
- Python 3.11, Python 3.12, Python 3.13, and Playwright checks completed successfully.
- The obsolete generic Python check was removed from the ruleset.
- The merge button became available only after all four required checks passed.
- No conflict with the base branch was detected.

#### Key takeaway

CI checks become real quality gates only when branch rules require them. Each critical layer must be explicitly protected so that an application change cannot be merged while a supported Python version or the UI test suite is failing.


---

## Day 49 — CI environment configuration and scheduled workflows

### What I learned

- Repository variables store non-sensitive configuration outside the workflow file.
- GitHub Actions variables are accessed with the `vars` context.
- Workflow-level `env` values are available to every job and step.
- Secrets should only be used for sensitive information such as tokens, passwords and private keys.
- Required configuration can be checked before running the test suite.
- Scheduled workflows run from the default branch.
- Fork pull requests do not normally receive repository secrets because their code is not trusted.
- `pull_request_target` can be dangerous when untrusted pull request code is executed with access to the base repository context.

### What I implemented

- Added the `QA_ENV` repository variable with the value `test`.
- Added the `UI_BASE_URL` repository variable with the TodoMVC environment URL.
- Exposed both repository variables as workflow environment variables.
- Added a CI configuration validation step.
- Passed the configured base URL to Playwright through the command line.
- Scheduled the workflow from Monday to Friday at 07:00 in the `Europe/Paris` timezone.

### Validation

- Python 3.11: 61 tests passed.
- Python 3.12: 61 tests passed.
- Python 3.13: 61 tests passed.
- Playwright UI: 24 tests passed.
- The CI configuration validation step passed.
- The workflow received `QA_ENV=test`.
- The workflow received `UI_BASE_URL=https://demo.playwright.dev`.

### Point to improve

Continue learning the security differences between repository variables, secrets, `pull_request` and `pull_request_target`.

---

## Day 50 — CI/CD and GitHub Actions consolidation

### Chapter review

I reviewed the complete CI pipeline built during Chapter 6:

- GitHub Actions workflow triggers;
- workflows, jobs and steps;
- Python version matrices;
- job dependencies;
- dependency caching;
- concurrency control;
- Playwright failure artifacts;
- repository variables and secrets;
- scheduled workflows;
- protected branches and required status checks.

### Assessment result

- Score: 13/15
- Percentage: 86.7%
- Result: Passed

### Strengths

- Understanding the purpose of continuous integration.
- Reading matrix and job dependency configurations.
- Distinguishing caches from test artifacts.
- Understanding how required checks protect the main branch.
- Diagnosing workflow failures from jobs, steps and artifacts.

### Points to consolidate

- Identifying every event configured to trigger a workflow.
- Understanding why secrets are protected from untrusted fork pull requests.

### Chapter outcome

Chapter 6 — CI/CD and GitHub Actions is complete.

The next chapter will focus on advanced Playwright techniques.

---

## Day 51 — Playwright browser context isolation

### What I learned

- A browser can contain several independent browser contexts.
- A browser context can contain several pages.
- Pages in the same context share cookies and local storage.
- Separate contexts represent independent user sessions.
- The Playwright `page` fixture already uses an isolated context for each test.
- Manually created browser contexts must be closed.
- Storage state can capture cookies and local storage.
- A new context can be initialized with an existing storage state.
- Playwright web-first assertions should be preferred over immediate Boolean checks.

### What I implemented

- Tested local storage sharing between two pages in the same context.
- Verified TodoMVC data isolation between separate contexts.
- Verified cookie isolation between browser contexts.
- Captured and restored TodoMVC data with `storage_state`.
- Created a multi-user scenario for Alice and Bob.
- Guaranteed context cleanup with `try` and `finally`.

### Validation

- Browser context tests: 5 passed.
- Playwright UI tests: 29 passed.
- Complete test suite: 90 passed.

### Point to remember

Assertion methods such as `to_have_count()` belong to the result of `expect(locator)`, not directly to the locator.

---

## Day 52 — Playwright network interception and API mocking

### What I learned

- `expect_response()` observes a network response triggered by a browser action.
- Network waiting must be prepared before the request is triggered.
- `page.route()` intercepts requests matching a URL.
- `route.fulfill()` returns a controlled response without using the real backend data.
- HTTP error responses can be simulated with custom status codes.
- `route.fetch()` calls the real backend before its response is modified.
- Network assertions and UI assertions validate different behavior.
- An unresolved route remains pending and normally causes a timeout.
- Mocked UI tests do not replace integration or backend tests.

### What I implemented

- Observed the real fruit API response.
- Replaced the fruit API response with deterministic mock data.
- Verified that mocked data was rendered by the interface.
- Simulated an HTTP 500 response.
- Fetched and patched a real API response.
- Previewed unreleased fruits without changing the backend.
- Applied a test-specific HTTPS configuration for a corporate certificate issue.

### Validation

- Network mocking tests: 5 passed.
- Playwright UI tests: 34 passed.
- Complete test suite: 95 passed.

### Points to remember

- Register routes before navigation.
- Match the endpoint actually called by the application.
- Use `route.fetch()` inside the route handler when modifying the intercepted response.
- Keep `ignore_https_errors` limited to tests where it is justified.

---

## Day 53 — Reusable Playwright authentication state

### What I learned

- Authentication can be stored in cookies, local storage or other browser storage.
- Playwright can save this data with `storage_state`.
- A new browser context can start with an existing authentication state.
- Sharing a storage snapshot is different from sharing a live browser context.
- Session-scoped fixtures can generate reusable state once.
- Function-scoped fixtures should create a fresh context for every test.
- Authentication state files may contain sensitive session information.
- Browser context isolation does not isolate server-side account data.

### What I implemented

- Generated a temporary authentication state file.
- Stored an authentication cookie and a user value in local storage.
- Verified the structure of the generated JSON state.
- Restored the state in a new browser context.
- Verified that a fresh context remains anonymous.
- Created a reusable authenticated page fixture.
- Verified that anonymous users do not inherit authenticated state.
- Added the Playwright authentication directory to `.gitignore`.
- Applied a targeted timeout to an external network response test.

### Validation

- Authentication state tests: 5 passed.
- Playwright UI tests: 39 passed.
- Complete test suite: 100 passed.

### Points to remember

- Never commit a real authentication state file.
- Reuse the state snapshot, not the same browser context.
- Use unique accounts or data when tests modify shared backend state.
- A successful rerun does not automatically erase evidence of a flaky test.

---

