# ADR-0008: GitHub Actions CI and Required Status Checks

- **Status:** Accepted
- **Date:** 2026-12-04

## Context

The backend is a Python 3.13 project managed with `uv`, and its tests are currently executed manually with `uv run pytest`. The repository is hosted on GitHub as a public repository. The `main` branch already requires a pull request, but no automated check verifies the test suite before a merge. `RECIPE.md` requires verifiable evidence before a task can be considered done, and the user requested that infrastructure and repository governance be hardened before continuing feature implementation.

A CI provider is a technical decision and therefore must be documented. The solution must be simple, reproducible, require no paid external service, and expose a status check that GitHub can enforce on `main`.

## Decision

Adopt **GitHub Actions** as the CI provider and add a single backend workflow at `.github/workflows/backend-ci.yml`.

- **Triggers:** `pull_request` targeting `main`, `push` to `main`, and `workflow_dispatch`.
- **Runner:** `ubuntu-latest` (GitHub-hosted).
- **Toolchain:** Python 3.13 managed by `uv`; `uv` pinned to `0.12.3`, the version validated locally.
- **Dependencies:** `uv sync --locked --dev`, so CI fails if `uv.lock` is out of date.
- **Tests:** `uv run pytest` in `backend/`.
- **Least privilege:** `permissions: contents: read` and `persist-credentials: false` on checkout.
- **Concurrency:** outdated runs for the same ref are cancelled.
- **Required check:** the job is named `Backend tests`; branch protection on `main` requires this context and requires the branch to be up to date before merging.
- **Admin bypass:** remains enabled (`enforce_admins: false`) to match the current repository policy. This can be hardened in a later decision.

## Consequences

- Pull requests cannot be merged while `Backend tests` fails, except through the existing admin bypass.
- The lockfile becomes part of the CI contract: dependency changes must update `uv.lock` in the same pull request.
- The job name `Backend tests` becomes part of the branch-protection contract; renaming it requires updating the protection rule.
- CI runs on Linux only in this phase. Windows-specific behavior is still validated locally on the target Windows 11 environment.
- Workflow changes are themselves reviewed through pull requests, because `main` requires a PR.
- The workflow uses GitHub Free standard runners. Public repositories have no Actions minute charge for standard runners; larger runners are never free and must not be introduced without a new ADR (ADR-0009).
- No secrets are required for the test job.

## Alternatives Considered

- **Local Git hooks only:** rejected because they are not enforceable on the server and can be bypassed or skipped by any contributor.
- **A different CI provider (Azure Pipelines, GitLab CI, CircleCI):** rejected because it adds an external account and integration without a concrete need; the repository already lives on GitHub.
- **Windows runner or an OS matrix:** deferred. It would better match the target environment but increases run time and cost; local validation covers Windows for now.
- **Pinning every action by commit SHA:** stronger supply-chain hardening, but not required for this step. Exact release tags are used instead.

## Diagram (Mermaid)

```mermaid
flowchart LR
    DEV[Developer] -->|push branch| PR[Pull Request to main]
    PR --> CI[GitHub Actions: Backend tests]
    CI -->|uv sync --locked --dev| DEPS[Locked dependencies]
    CI -->|uv run pytest| TESTS[29+ tests]
    TESTS -->|pass| CHECK{Required check OK?}
    CHECK -->|yes| MERGE[Merge allowed]
    CHECK -->|no| BLOCK[Merge blocked]
    MERGE --> MAIN[main]
    MAIN -->|push event| CI
```
