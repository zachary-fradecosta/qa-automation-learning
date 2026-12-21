import pytest
from playwright.sync_api import Page, Route, expect



@pytest.mark.ui
@pytest.mark.regression
def test_fruit_page_receives_successful_api_response(page: Page, base_url):
    api_mocking_url = f"{base_url.rstrip('/')}/api-mocking"
    fruits_api_url = (
        f"{base_url.rstrip('/')}/api-mocking/api/v1/fruits"
    )

    with page.expect_response(fruits_api_url, timeout=60_000) as response_info:
        page.goto(api_mocking_url)

    response = response_info.value
    data = response.json()

    assert response.status == 200
    assert response.request.method == "GET"
    assert isinstance(data, list)
    assert len(data) > 0


@pytest.mark.ui
@pytest.mark.regression
def test_fruit_page_renders_mocked_api_response(page: Page, base_url):
    api_mocking_url = f"{base_url.rstrip('/')}/api-mocking"
    fruits_api_url = f"{base_url.rstrip('/')}/api-mocking/api/v1/fruits"

    mock_fruits = [{"id": 501, "name": "Dragonfruit"}]

    page.route(fruits_api_url, lambda route: route.fulfill(
        status=200,
        json=mock_fruits,
    ))
    with page.expect_response(fruits_api_url, timeout=60_000) as response_info:
        page.goto(api_mocking_url)

    response = response_info.value
    data = response.json()

    assert data == mock_fruits
    expect(page.get_by_text("Dragonfruit", exact=True)).to_be_visible()

@pytest.mark.ui
@pytest.mark.regression
def test_fruit_api_can_return_server_error(page: Page, base_url):
    api_mocking_url = f"{base_url.rstrip('/')}/api-mocking"
    fruits_api_url = f"{base_url.rstrip('/')}/api-mocking/api/v1/fruits"

    page.route(fruits_api_url, lambda route: route.fulfill(
        status=500,
        json={"detail": "Mock server error"},
    ))
    with page.expect_response(fruits_api_url, timeout=60_000) as response_info:
        page.goto(api_mocking_url)

    response = response_info.value
    data = response.json()
    
    assert response.status == 500
    assert data == {"detail": "Mock server error"}

@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.browser_context_args(ignore_https_errors=True)
def test_fruit_page_renders_patched_api_response(page: Page, base_url):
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

    api_mocking_url = f"{base_url.rstrip('/')}/api-mocking"
    fruits_api_url = f"{base_url.rstrip('/')}/api-mocking/api/v1/fruits"

    page.route(fruits_api_url, handle_fruits)
    with page.expect_response(fruits_api_url, timeout=60_000) as response_info:
        page.goto(api_mocking_url)

    response = response_info.value
    data = response.json()

    assert response.status == 200
    assert {"id": 999, "name": "QA Orange"} in data
    expect(page.get_by_text("QA Orange", exact=True)).to_be_visible()


@pytest.mark.ui
@pytest.mark.regression
def test_unreleased_fruits_can_be_previewed(page: Page, base_url):
    api_mocking_url = f"{base_url.rstrip('/')}/api-mocking"
    fruits_api_url = f"{base_url.rstrip('/')}/api-mocking/api/v1/fruits"

    mock_unreleased_fruits = [
        {"id": 1001, "name": "QA Pear"}, 
        {"id": 1002, "name": "Automation Berry"},
    ]

    page.route(fruits_api_url, lambda route: route.fulfill(
        status=200,
        json=mock_unreleased_fruits,
    ))
    with page.expect_response(fruits_api_url, timeout=60_000) as response_info:
        page.goto(api_mocking_url)

    response = response_info.value
    data = response.json()

    assert response.status == 200
    assert response.request.method == "GET"
    assert data == mock_unreleased_fruits
    expect(page.get_by_text("QA Pear", exact=True)).to_be_visible()
    expect(page.get_by_text("Automation Berry", exact=True)).to_be_visible()