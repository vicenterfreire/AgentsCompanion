# Feature: Continuous Integration

- **Status:** in progress (TASK-010)

## 1. Overview

Automate the backend test suite on GitHub so every pull request targeting `main` is validated before merge. The pipeline runs the same commands used locally: `uv sync --locked --dev` and `uv run pytest` inside `backend/`.

## 2. User value / problem solved

Manual test execution depends on the developer remembering to run it, and it produces no enforceable evidence. A required status check makes the test result visible and blocks merges of changes that break the domain rules, while keeping the workflow reproducible and independent of the local machine.

## 3. Scope (in / out)

### In

- GitHub Actions workflow for the backend.
- Trigger on pull requests to `main`, pushes to `main`, and manual dispatch.
- Python 3.13 managed by `uv`, with a pinned `uv` version.
- Installation from the committed `uv.lock`.
- Test execution with `pytest`.
- Required status check `Backend tests` on `main`.
- Minimal token permissions and cancelled superseded runs.
- Documentation, ADR, task registry and code index updates.

### Out

- Frontend/Flutter CI (the client does not exist yet).
- Windows runner or multi-OS matrix.
- Coverage thresholds, linting, type checking and security scanners.
- Automatic releases, artifact publishing or deployment.
- Secrets management.

## 4. Dependencies

- Public GitHub repository with Actions enabled.
- `.github/workflows/backend-ci.yml` (this feature).
- `backend/pyproject.toml` and `backend/uv.lock`.
- Branch protection on `main`.
- ADR-0008.

## 5. Task breakdown (minor tasks)

1. TASK-010.1: Write ADR-0008 and this feature document.
2. TASK-010.2: Add the backend CI workflow.
3. TASK-010.3: Open a pull request and validate the `Backend tests` check.
4. TASK-010.4: Require the `Backend tests` status check on `main`.
5. TASK-010.5: Update `CONTEXT.md`, `CODE_INDEX.md`, `README.md` and `ROADMAP.md`.

## 6. Acceptance criteria

- [ ] The workflow runs on pull requests to `main` and on pushes to `main`.
- [ ] The job installs dependencies from `uv.lock` and fails if the lockfile is stale.
- [ ] The job runs `uv run pytest` and passes.
- [ ] The check is named `Backend tests` and is required on `main`.
- [ ] A pull request with a failing test cannot be merged without admin bypass.
- [ ] Permissions are read-only and checkout does not persist credentials.
- [ ] Documentation reflects the pipeline and the required check.

## 7. Mermaid diagrams

### Pipeline

```mermaid
flowchart TB
    TRIGGER[PR or push to main] --> CHECKOUT[Checkout repository]
    CHECKOUT --> UV[Setup uv + Python 3.13]
    UV --> SYNC[uv sync --locked --dev]
    SYNC --> TEST[uv run pytest]
    TEST --> RESULT{Pass?}
    RESULT -->|yes| GREEN[Backend tests success]
    RESULT -->|no| RED[Backend tests failure]
```

### Pull request flow

```mermaid
sequenceDiagram
    participant Dev as Developer
    participant GH as GitHub
    participant CI as GitHub Actions
    participant Main as main
    Dev->>GH: Open pull request
    GH->>CI: Trigger Backend CI
    CI->>CI: Install locked dependencies
    CI->>CI: Run pytest
    alt tests pass
        CI-->>GH: Backend tests success
        GH-->>Dev: Merge allowed
        Dev->>Main: Merge pull request
    else tests fail
        CI-->>GH: Backend tests failure
        GH-->>Dev: Merge blocked
    end
```
