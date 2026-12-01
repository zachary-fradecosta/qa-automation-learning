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