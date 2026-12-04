# Feature: Repository Governance

- **Status:** in progress (TASK-011)

## 1. Overview

Standardize repository collaboration and keep all automation inside the GitHub Free plan at zero cost. This feature adds pull-request and issue templates, Dependabot configuration, a security policy and language-agnostic cost rules in `RECIPE.md`.

## 2. User value / problem solved

Contributors get a consistent checklist for changes and reports, dependencies are updated automatically, and new infrastructure cannot silently introduce paid runners, actions or plans. The policy is reusable across projects and programming languages, so the zero-cost requirement does not need to be repeated every time.

## 3. Scope (in / out)

### In

- Pull-request template with documentation, tests, secrets and cost checks.
- Issue forms for bug reports and feature requests.
- Dependabot version updates for `github-actions` and `uv`.
- Dependabot security alerts and automated security fixes, where the token permits.
- `SECURITY.md` with private vulnerability reporting guidance.
- Language-agnostic zero-cost policy in `RECIPE.md`.
- ADR-0009 and this feature document.
- Documentation, task registry and code index updates.

### Out

- Paid GitHub plans, larger runners, paid marketplace actions or paid GitHub Apps.
- Self-hosted runners.
- Enforcing code-owner reviews (can be revisited later).
- Release automation, deployment or package publishing.
- Frontend/Flutter-specific pipelines.

## 4. Dependencies

- Public GitHub repository on the Free plan.
- Existing backend CI and required `Backend tests` check (ADR-0008).
- ADR-0009.
- `gh` authenticated with repository admin permissions for settings that are not stored in files.

## 5. Task breakdown (minor tasks)

1. TASK-011.1: Write ADR-0009 and this feature document.
2. TASK-011.2: Add PR template, issue forms and `SECURITY.md`.
3. TASK-011.3: Add Dependabot configuration for GitHub Actions and `uv`.
4. TASK-011.4: Add the zero-cost, language-agnostic policy to `RECIPE.md`.
5. TASK-011.5: Enable Dependabot alerts/security updates and create labels.
6. TASK-011.6: Validate YAML, open a pull request and merge with green CI.
7. TASK-011.7: Update `CONTEXT.md`, `CODE_INDEX.md`, `README.md` and `ROADMAP.md`.

## 6. Acceptance criteria

- [ ] `.github/pull_request_template.md` exists and includes the zero-cost and secrets checks.
- [ ] Issue forms exist for bugs and feature requests, with required fields.
- [ ] `.github/dependabot.yml` targets `github-actions` and `uv`, weekly, with grouped minor/patch updates.
- [ ] Dependabot alerts and automated security fixes are enabled, or the limitation is documented.
- [ ] `SECURITY.md` explains how to report vulnerabilities privately.
- [ ] `RECIPE.md` contains a language-agnostic zero-cost policy.
- [ ] All YAML files parse successfully.
- [ ] CI passes and the pull request is merged.
- [ ] Documentation and task registry are updated.

## 7. Mermaid diagrams

### Governance flow

```mermaid
flowchart TB
    CONTRIB[Contributor] --> PR[Pull request template]
    PR --> CI[Backend tests required]
    PR --> REVIEW[Review and conversation resolution]
    CI --> MERGE[Merge to main]
    BOT[Dependabot] -->|weekly PRs| CI
    RULES[RECIPE.md zero-cost policy] --> PR
    ADR[ADR-0009] --> RULES
```

### Cost gate

```mermaid
sequenceDiagram
    participant Dev as Contributor
    participant PR as Pull Request
    participant Rev as Reviewer
    Dev->>PR: Open change with cost checklist
    PR->>PR: Run required CI check
    alt free-tier change
        PR-->>Rev: Ready for review
        Rev->>PR: Approve and merge
    else paid runner, action or plan
        PR-->>Rev: Blocked by policy
        Rev->>Dev: Require ADR and user approval
    end
```
