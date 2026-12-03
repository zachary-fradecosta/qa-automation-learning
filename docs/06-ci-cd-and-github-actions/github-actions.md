# GitHub Actions

## Workflow location

GitHub Actions workflows are stored in:

`.github/workflows/`

Each workflow is described in a YAML file.

## Core concepts

- **Workflow:** the complete automated process.
- **Event:** the action that starts a workflow, such as a push or pull request.
- **Job:** a group of steps executed on the same runner.
- **Runner:** the temporary machine executing the job.
- **Step:** an individual action or terminal command.
- **Action:** a reusable component executed with `uses`.
- **Command:** a terminal instruction executed with `run`.

## Current workflow

The Python test workflow:

- runs on pushes to `main`;
- runs on pull requests targeting `main`;
- supports manual execution;
- uses an Ubuntu runner;
- installs Python 3.13;
- installs dependencies from `requirements.txt`;
- executes all tests except UI tests;
- stops after ten minutes if the job is blocked.

## Test command used in CI

`python -m pytest -m "not ui" -v`

The expression `not ui` excludes tests marked with `@pytest.mark.ui`.

## Dependency installation

`python -m pip install --upgrade pip`

`python -m pip install -r requirements.txt`

Using `python -m pip` ensures that dependencies are installed for the Python interpreter configured by the workflow.

## CI result

The first successful CI execution completed with:

`61 passed, 24 deselected`


## Playwright Tests in CI

Playwright UI tests run in a separate GitHub Actions job from Python and API tests.

The workflow contains:

- `non-ui-tests` for Python and API validation;
- `ui-tests` for browser-based validation.

The UI job installs the Python dependencies before installing Chromium and its Linux system dependencies.

### Install Chromium

`python -m playwright install --with-deps chromium`

Specifying `chromium` avoids installing Firefox and WebKit when they are not required by the workflow.

### Run UI Tests

`python -m pytest -m ui --browser chromium -v`

Playwright runs in headless mode by default in CI.

## Job Dependencies

The UI job uses:

`needs: non-ui-tests`

This means the Playwright job runs only when the Python and API test job succeeds.

This avoids consuming browser-testing resources when a faster validation stage has already failed.

## Pinning Runner Versions

The workflow uses:

`runs-on: ubuntu-24.04`

A fixed runner version provides a more reproducible environment than `ubuntu-latest`.

The first Playwright CI execution failed because `ubuntu-latest` had moved to Ubuntu 26.04 while the project used an older Playwright version that did not support Chromium on that operating system.

The failure happened during browser installation, before any UI test was executed.

### Failure Classification

`CI environment compatibility issue`

This was not an application defect or test defect.

## Successful CI Flow

`Python and API tests → Playwright UI tests → Workflow success`


## Playwright Failure Artifacts

GitHub-hosted runners are temporary. Files created during a job are deleted when the runner is removed unless they are uploaded as artifacts.

Playwright stores traces and failure screenshots in:

`test-results/`

The UI job preserves these files after a test failure with:

```yaml
- name: Upload Playwright failure artifacts
  if: failure()
  uses: actions/upload-artifact@v7
  with:
    name: playwright-failure-artifacts
    path: test-results/
    retention-days: 7
    if-no-files-found: ignore



## Dependency Caching

The workflow uses the built-in pip cache provided by `actions/setup-python`.

```yaml
with:
  python-version: "3.13"
  cache: "pip"
  cache-dependency-path: requirements.txt
```

The cache stores files downloaded by pip. It does not replace dependency installation on a new runner.

The workflow must therefore continue to execute:

```bash
python -m pip install -r requirements.txt
```

When `requirements.txt` changes, its hash changes and GitHub creates a new cache.

## Minimal Workflow Permissions

The workflow only needs permission to read the repository content:

```yaml
permissions:
  contents: read
```

This follows the principle of least privilege.

## Workflow Concurrency

The workflow prevents obsolete executions from consuming CI resources:

```yaml
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
```

Runs using the same workflow and Git reference belong to the same concurrency group.

When a newer run starts:

1. the older run is cancelled;
2. the newer run continues;
3. only the latest code revision is fully validated.

## Concurrency Validation

The concurrency policy was validated with two manual executions on `main`.

- The first run was cancelled after 12 seconds.
- GitHub reported that a higher-priority request existed.
- The replacement run completed successfully.
- The successful run completed in 1 minute and 20 seconds.


## Python Compatibility Matrix

The non-UI test job validates the project on multiple Python versions:

```yaml
strategy:
  fail-fast: false
  max-parallel: 2
  matrix:
    python-version:
      - "3.11"
      - "3.12"
      - "3.13"
```

The matrix value configures both the job name and Python installation:

```yaml
name: Python and API tests (Python ${{ matrix.python-version }})

steps:
  - name: Set up Python
    uses: actions/setup-python@v7
    with:
      python-version: ${{ matrix.python-version }}
      cache: "pip"
      cache-dependency-path: requirements.txt
```

### Matrix Behavior

The logical `non-ui-tests` job expands into three job executions:

- Python 3.11;
- Python 3.12;
- Python 3.13.

`fail-fast: false` allows every Python version to complete even when another version fails.

`max-parallel: 2` limits the matrix to two simultaneous runners.

The Playwright job keeps a controlled configuration using Python 3.13 and Chromium.

Because the UI job uses `needs: non-ui-tests`, it starts only after every Python matrix variation succeeds.

### Combination Risk

Combining three Python versions, three operating systems, and three browsers would create:

`3 × 3 × 3 = 27 jobs`

Pull requests should use a focused compatibility matrix. Broader combinations can be reserved for scheduled workflows or release validation.

## Pull Request Quality Gates

- Pull Requests are required for changes targeting main.
- All three Python matrix checks are required.
- The Playwright UI check is required.
- Pull Request branches must be up to date.
- Force pushes and branch deletion are protected.
- No bypass actor is configured.


## Repository variables, secrets and scheduled workflows

Non-sensitive configuration should be stored as GitHub repository variables under **Settings → Secrets and variables → Actions → Variables**.

Example repository variables:

| Variable | Example value | Purpose |
|---|---|---|
| `QA_ENV` | `test` | Selects the API test environment |
| `UI_BASE_URL` | `https://demo.playwright.dev` | Selects the UI test environment |

Repository variables can be exposed to the workflow environment:

```yaml
env:
  QA_ENV: ${{ vars.QA_ENV }}
  UI_BASE_URL: ${{ vars.UI_BASE_URL }}
```

The runner can then access them as regular environment variables:

```yaml
- name: Validate CI configuration
  run: |
    test -n "$QA_ENV"
    test -n "$UI_BASE_URL"
```

The configured UI URL can override the local Pytest base URL:

```yaml
- name: Run Playwright UI tests
  run: python -m pytest -m ui --browser chromium -v --base-url "$UI_BASE_URL"
```

Repository variables are appropriate for non-sensitive values. Passwords, access tokens, API keys and private keys must be stored as GitHub Actions secrets and referenced with the `secrets` context.

Scheduled workflows use cron expressions and run from the default branch. The following configuration runs the workflow from Monday to Friday at 07:00 in the `Europe/Paris` timezone:

```yaml
on:
  schedule:
    - cron: "0 7 * * 1-5"
      timezone: "Europe/Paris"
```

Secrets are normally unavailable to workflows triggered by pull requests from forks because the proposed code is untrusted. `pull_request_target` must be handled carefully: checking out and executing untrusted pull request code in the base repository context could expose secrets or allow unauthorized actions.


