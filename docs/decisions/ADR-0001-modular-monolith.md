# ADR-0001: Modular Monolith

- **Status:** Accepted
- **Date:** 2026-12-04

## Context

The MVP is developed and operated by an individual, has a small local workload and needs clear boundaries without distributed-system overhead.

## Decision

Use one backend application organized into domain, application, infrastructure and API modules. Keep provider adapters isolated within the application process initially.

## Consequences

- Simple local deployment and debugging.
- No network calls between internal modules.
- Module boundaries must be enforced through dependency direction and tests.
- Scaling into separate services is not an MVP concern.

## Alternatives Considered

- Microservices: rejected due to operational complexity.
- Single flat module: rejected because provider protocols and business rules would become coupled.

## Diagram (Mermaid)

```mermaid
flowchart TB
    API[API] --> APP[Application]
    AD[Adapters] --> APP
    APP --> DOM[Domain]
    APP --> INF[Infrastructure]
    INF --> DB[(SQLite)]
```
