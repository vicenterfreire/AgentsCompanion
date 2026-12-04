# ADR-0009: GitHub Free Plan and Zero-Cost Repository Governance

- **Status:** Accepted
- **Date:** 2026-12-04

## Context

The project is hosted on GitHub and must operate at **zero cost**. This constraint applies to the current repository and to infrastructure patterns reused in future projects, so it must be documented in a language-agnostic way instead of being repeated per project.

GitHub plan capabilities and billing depend on repository visibility, runner type and feature tier:

- Standard GitHub-hosted runners are free and unlimited for **public** repositories.
- Private repositories on GitHub Free include a monthly compute allowance (documented as USD 12 in late 2026, roughly 2,000 standard Linux minutes) and are billed after that.
- Larger runners are billed even for public repositories.
- Dependabot, issue/PR templates, branch protection for public repositories and public-repository security features are available without payment.
- Self-hosted runners have no GitHub fee but require hardware and maintenance, so they are not free in practice.
- Third-party GitHub Apps and marketplace actions can have their own pricing.

The repository already has a required CI check (ADR-0008). The next step is to add contribution templates, dependency automation and explicit cost guardrails without introducing paid services.

## Decision

Adopt the **GitHub Free plan with a zero-cost budget** as a hard constraint for this repository and as a reusable policy for future projects.

- Keep the repository **public** and use standard GitHub-hosted runners only.
- Allow only free-tier capabilities: branch protection/rulesets, required checks, Dependabot, issue forms, PR templates, `SECURITY.md`, `CODEOWNERS` and public-repository security features.
- Do **not** introduce larger runners, paid marketplace actions, paid GitHub Apps, paid plans or self-hosted runners without a new ADR that states the cost and operational impact.
- Configure Dependabot for `github-actions` and `uv`, weekly, with grouped minor/patch updates, a pull-request limit and cooldown for `uv`.
- Add language-agnostic PR and issue templates that ask contributors to confirm the free-tier constraint.
- Put the policy in `RECIPE.md` as a reusable, language-agnostic rule set; keep language-specific pipelines isolated per component.
- Require every new workflow, action or integration to declare plan tier, repository visibility, runner type, storage impact and expected cost.
- Keep automation cheap: pinned action versions, least-privilege permissions, concurrency cancellation, caches and timeouts.
- Treat third-party checks as optional unless separately approved; a third-party check must not be required for merge if its free tier is unverified.
- If repository visibility, plan limits or pricing change, re-evaluate costs in a new ADR.

## Consequences

- The current public repository can run standard CI without Actions charges.
- Dependabot PRs consume CI runs, but those runs remain free because the repository is public and uses standard runners.
- Branch protection and security features are available on the Free plan because the repository is public; making it private would remove some of them and consume the private allowance.
- Larger runners and paid actions are prohibited by default, even if convenient.
- The policy is reusable across languages and projects because it lives in `RECIPE.md`, not in a Python-specific document.
- Contributors are reminded of the cost constraint in the PR template and feature-request form.
- The user should keep a **USD 0 budget/billing alert** enabled in GitHub account settings as an additional safeguard; this is a manual account setting, not a repository file.

## Alternatives Considered

- **GitHub Pro/Team/Enterprise:** rejected because they add recurring cost without a required capability for this project.
- **Private repository on GitHub Free:** rejected for the MVP because it consumes the limited private compute allowance and reduces available branch-protection features.
- **Self-hosted runners:** rejected because they move cost to hardware and maintenance instead of eliminating it.
- **No CI or no dependency automation:** rejected because it weakens quality and security without saving money on a public repository.
- **Per-language cost documents:** rejected because the policy must be reusable and language-agnostic.

## Diagram (Mermaid)

```mermaid
flowchart TD
    START[New workflow, action or integration] --> VIS{Public repository?}
    VIS -->|yes| RUNNER{Standard GitHub-hosted runner?}
    VIS -->|no| PRIVATE[Check Free-plan allowance and feature limits]
    RUNNER -->|yes| FREE[Zero cost: allowed]
    RUNNER -->|no| PAID[Larger or paid runner: requires ADR]
    PRIVATE --> TIER{Free-tier feature and within allowance?}
    TIER -->|yes| FREE
    TIER -->|no| PAID
    PAID --> ASK[Stop and ask the user]
```
