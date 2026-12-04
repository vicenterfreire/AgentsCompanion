# ADR-0002: SQLite Persistence

- **Status:** Accepted
- **Date:** 2026-12-04

## Context

The MVP runs on one PC, stores local event/session history and has no multi-host or high-write requirement.

## Decision

Use SQLite as the initial persistent store. Enable foreign key enforcement and transactions. Store timestamps in UTC. Keep persistence behind repository interfaces where useful to the domain/application boundary.

## Consequences

- No database server to install or maintain.
- Easy local backup.
- Write concurrency and migration strategy must be tested.
- Do not add an ORM or migration framework without evaluating its value and documenting the choice.

## Alternatives Considered

- PostgreSQL: unnecessary operational overhead for the single-host MVP.
- In-memory storage: loses approvals and history on restart.

## Diagram (Mermaid)

```mermaid
flowchart LR
    USE[Use Cases] --> REPO[Repository Contract]
    REPO --> SQLITE[(SQLite)]
```
