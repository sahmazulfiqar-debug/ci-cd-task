# CI/CD Pipeline Task

[https://github.com/sahmazulfiqar-debug/ci-cd-task/actions/workflows/ci.yml/badge.svg]

## What Each Workflow Step Does
1. **Checkout code:** Downloads the repository code onto the GitHub Actions runner.
2. **Set up Python:** Installs Python 3.11 on the runner environment.
3. **Install dependencies:** Installs `flask` and `pytest` from `requirements.txt`.
4. **Run automated tests:** Runs `pytest -v` to execute 3 automated unit tests (`test_add`, `test_is_even`, and `test_home_route`).
5. **Build Docker image:** Builds the Docker image (`ci-cd-task:latest`) using the `Dockerfile`.

## Screenshots

### Failed Run (Broken Test on `test-failure` Branch)
[failed.png]

### Passing Run (All Steps Passed)
[passed.png]
