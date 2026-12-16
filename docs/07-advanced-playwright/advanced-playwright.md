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


## Network interception and API mocking

Playwright can observe, intercept, replace and modify HTTP requests made by the browser.

### Observing a response

Use `expect_response()` before the action that triggers the network request:

```python
with page.expect_response(api_url) as response_info:
    page.goto(application_url)

response = response_info.value

assert response.status == 200
assert response.request.method == "GET"
```

The waiting mechanism must be prepared before the request is triggered.

### Intercepting a request

Register a route before navigating to the page:

```python
page.route(api_url, handler)
page.goto(application_url)
```

Every intercepted route must receive a decision:

| Method | Behavior |
|---|---|
| `route.continue_()` | Sends the request to the real server |
| `route.fulfill()` | Returns a controlled response |
| `route.abort()` | Simulates a network failure |
| `route.fetch()` | Calls the real server and returns its response |
| `route.fallback()` | Passes the request to another matching handler |

A route that receives no decision remains pending and normally causes a timeout.

### Returning mock JSON

```python
def handle_fruits(route: Route):
    route.fulfill(
        status=200,
        json=[
            {
                "id": 501,
                "name": "Dragonfruit",
            }
        ],
    )
```

A complete mock makes the UI test deterministic and prevents the real backend response from controlling the test data.

### Simulating an HTTP error

```python
route.fulfill(
    status=500,
    json={
        "detail": "Mock server error",
    },
)
```

An HTTP error response is different from `route.abort()`. A status such as `500` is still a valid HTTP response, while an aborted request simulates a network-level failure.

### Modifying a real response

```python
def handle_fruits(route: Route):
    original_response = route.fetch()
    patched_data = original_response.json()

    patched_data.append(
        {
            "id": 999,
            "name": "QA Orange",
        }
    )

    route.fulfill(
        response=original_response,
        json=patched_data,
    )
```

This strategy still contacts the real backend, then modifies its response before the browser receives it.

### Network and UI assertions

A network assertion verifies the intercepted response:

```python
assert response.status == 200
assert response.json() == expected_payload
```

A Playwright assertion verifies that the interface used the response:

```python
expect(
    page.get_by_text("Dragonfruit", exact=True)
).to_be_visible()
```

Both assertions provide complementary evidence.

### TLS errors with `route.fetch()`

In environments that intercept HTTPS traffic, `route.fetch()` may reject the certificate chain.

A test-specific context option can be used when the external test environment is trusted:

```python
@pytest.mark.browser_context_args(
    ignore_https_errors=True
)
```

This option should not be enabled globally because it could hide a genuine certificate defect.

### Testing limitation

A mocked UI test proves that the frontend handles controlled API data. It does not prove that the real backend returns that data or that the complete integration works.