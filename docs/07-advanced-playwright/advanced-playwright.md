# Advanced Playwright

This guide contains the advanced Playwright concepts introduced during Chapter 7.

## Browser context isolation

Playwright uses the following hierarchy:

```text
Browser
└── BrowserContext
    └── Page
```

A browser can contain several independent browser contexts, and a context can contain several pages.

Pages created inside the same context share browser session data such as cookies and local storage. Separate contexts represent isolated browser sessions and do not share this data.

The Pytest Playwright `page` fixture already belongs to a fresh browser context created for the current test.

## Creating a context manually

Manual contexts are useful when a single test must represent multiple users:

```python
context = browser.new_context()

try:
    page = context.new_page()
    page.goto("https://example.com")
finally:
    context.close()
```

A manually created context should always be closed, including when the test fails.

## Same-context state sharing

Two pages created from the same context share browser storage:

```python
first_page = context.new_page()
second_page = context.new_page()
```

This can be used to verify that data stored in local storage remains available across tabs belonging to the same user session.

## Separate user sessions

Independent users should use independent contexts:

```python
alice_context = browser.new_context()
bob_context = browser.new_context()
```

Data created by Alice should not be visible in Bob's context.

This approach prevents state leakage and supports reliable parallel execution.

## Cookie isolation

Cookies belong to a browser context:

```python
context.add_cookies(
    [
        {
            "name": "qa_session",
            "value": "context-a",
            "url": "https://example.com",
        }
    ]
)
```

Cookies can be inspected with:

```python
cookies = context.cookies()
```

Assertions should target a cookie by name instead of assuming that it is the only cookie in the context.

## Storage state

A context can export its current state:

```python
storage_state = context.storage_state()
```

A new context can then start with that state:

```python
restored_context = browser.new_context(
    storage_state=storage_state
)
```

Storage state can include cookies and local storage. It can be used to restore application data or an authenticated session.

Authentication storage files may contain sensitive session information and should not be committed to the repository.

## Web-first assertions

Prefer Playwright assertions:

```python
expect(locator).to_be_visible()
expect(locator).to_have_count(0)
```

over immediate Boolean assertions:

```python
assert locator.is_visible()
```

Playwright assertions retry until the expected condition is met or the assertion timeout expires.