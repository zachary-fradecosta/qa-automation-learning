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



