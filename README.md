# 🚀 QA Automation Learning Journey

> A 90-day hands-on journey to become a QA Automation Engineer using Python, Pytest, Playwright and modern testing practices.

---

## 🎯 Project Goal

This repository documents my progression from manual QA to QA Automation.

Rather than following isolated tutorials, I am building a real automation framework step by step while learning the concepts used in professional QA teams.

The objective is to understand not only **how** to automate tests, but also **why** frameworks are designed this way.

---

## 🛠️ Tech Stack

### Current

- Python
- JSON
- Pytest
- Requests
- API Testing
- Playwright
- Page Object Model
- Git
- GitHub

### Coming Soon

- GitHub Actions
- CI/CD
- Test Reporting
- Parallel Execution
- Secrets Management

---

## 📂 Repository Structure

```text
qa-automation-learning/
│
├── .github/
│   └── workflows/
│       └── python-tests.yml
│
├── data/
│   └── users.json                              # Local test data
│
├── docs/                                       # QA Automation reference guides
│   ├── api-requests.md
│   ├── api-response-validation.md
│   ├── api-test-architecture.md
│   ├── git-and-github.md
│   ├── learning-journal.md
│   ├── pytest.md
│   └── python-project.md
│
├── pages/
│   ├── __init__.py
│   └── todo_page.py
│
├── schemas/
│   ├── __init__.py
│   └── profile_schema.py                     # JSON Schema for profile responses
│
├── scripts/                                    # Standalone learning demonstrations
│   ├── day04_demo.py
│   ├── api_client.py                            # Reusable API client functions
│   ├── api_demo.py
│   ├── api_post_demo.py
│   ├── api_put_demo.py
│   └── api_delete_demo.py
│
├── tests/                                      # Automated test suite
│   ├── conftest.py                             # Shared Pytest fixtures
│   ├── test_api_client.py                      # Mocked API client tests
│   ├── test_api_config.py                      # API environment configuration tests
│   ├── test_api_posts.py
│   ├── test_api_session.py                     
│   ├── test_api_users.py
│   ├── test_statistics.py
│   ├── test_user_helpers.py
│   └── ui/
│       ├── conftest.py
│       ├── test_ci_artifacts.py
│       ├── test_cross_browser.py
│       ├── test_playwright_homepage.py
│       ├── test_todo_app.py
│       ├── test_todo_end_to_end.py
│       ├── test_todo_filters.py
│       ├── test_todo_page_object.py
│       └── test_ui_config.py
│
├── utils/                                      # Application helper functions
│   ├── api_config.py                           # Safe API environment configuration
│   ├── json_loader.py
│   ├── statistics.py
│   └── user_helpers.py
│
├── .gitignore
├── pytest.ini                                  # Pytest configuration and markers
├── README.md
└── requirements.txt
```

⚠️ This temporary structure will evolve into a real automation framework during the learning journey.

---

## Documentation

The `docs/` folder contains practical reference guides for the technologies and commands used in this project.

- [Documentation Index](docs/README.md)
- [Daily Learning Journal](docs/learning-journal.md)
- [Python Project Guide](docs/01-python-and-qa-foundations/python-project.md)
- [Git and GitHub Guide](docs/01-python-and-qa-foundations/git-and-github.md)
- [Pytest Guide](docs/02-pytest-fundamentals/pytest.md)
- [API Requests Guide](docs/03-api-testing-fundamentals/api-requests.md)
- [API Response Validation Guide](docs/03-api-testing-fundamentals/api-response-validation.md)
- [API Test Architecture Guide](docs/04-api-test-architecture/api-test-architecture.md)
- [Playwright Fundamentals](docs/05-playwright-fundamentals/playwright.md)
- [CI/CD and GitHub Actions](docs/06-ci-cd-and-github-actions/github-actions.md) 

These guides are updated as new tools and QA Automation concepts are learned.

---

## 📈 Learning Progress

| Chapter | Days | Main Topics | Status |
|---|---:|---|---|
| 1. Python and QA Foundations | 1–6 | Python basics, functions, JSON, modules, assertions and QA thinking | ✅ Completed |
| 2. Pytest Fundamentals | 7–12 | Test discovery, fixtures, parametrization, markers, negative testing and factories | ✅ Completed |
| 3. API Testing Fundamentals | 13–18 | GET, POST, PUT, PATCH, DELETE and response validation | ✅ Completed |
| 4. API Test Architecture | 19–32 | Sessions, configuration, environments, mocks, error handling, timeouts, filtering, pagination, authentication, JSON Schema and reusable API clients | ✅ Completed |
| 5. Playwright Fundamentals | 33–42 | Browser automation, locators, actions, assertions and waiting strategies | ✅ Completed |
| 6. UI Test Architecture | 43–52 | Pytest fixtures, test data, Page Object Model and reusable components | 🟡 In progress |
| 7. Advanced Playwright | 53–59 | Multiple pages, frames, downloads, uploads, network mocking and cross-browser testing | ⏳ Planned |
| 8. API and UI Integration | 60–64 | API-based setup, UI verification and end-to-end workflows | ⏳ Planned |
| 9. Test Reporting | 65–69 | HTML reports, Allure, screenshots, traces and test artifacts | ⏳ Planned |
| 10. SQL for QA Automation | 70–75 | Queries, filters, joins, aggregations and database validation | ⏳ Planned |
| 11. Framework Quality | 76–80 | Logging, secrets, linting, formatting, dependencies and flaky-test prevention | ⏳ Planned |
| 12. CI/CD with GitHub Actions | 81–85 | Automated pipelines, markers, secrets, reports and artifacts | ⏳ Planned |
| 13. Final Portfolio Project | 86–90 | Complete automation framework, documentation, CI/CD and final review | ⏳ Planned |

### Current Focus

**Chapter 6 — CI/CD and GitHub Actions**

Status: 🟡 In Progress

Validation:

- 61 Python and API tests passing in CI
- 24 Playwright UI tests passing in CI
- 85 project tests passing
- 2 dependent GitHub Actions jobs configured
- Playwright failure artifacts validated
- Ubuntu runner version pinned for reproducible execution

Next planned focus:

**Workflow performance and pull request quality gates**

---

## 🎯 Final Goal

By the end of this journey, this repository will contain:

- UI Automation with Playwright
- API Testing
- Pytest
- Page Object Model
- Fixtures
- Reporting
- GitHub Actions
- Professional project structure

---

## 👨‍💻 About

This project is part of my journey to become a QA Automation Engineer.


---
