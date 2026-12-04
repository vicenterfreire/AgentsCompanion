# ADR-0004: Provider-Specific Agent Adapters

- **Status:** Accepted
- **Date:** 2026-12-04

## Context

Agent tools expose different protocols, event models and permission lifecycles. Provider-specific details must not leak into business rules.

## Decision

Implement one adapter per supported provider/surface. Adapters normalize incoming events and approval requests into internal contracts and translate decisions back into the native protocol. Define capabilities per adapter.

## Consequences

- Core remains independent of provider protocols.
- Each adapter needs contract and end-to-end tests.
- Abstraction must remain minimal and evolve from the first real integration.
- A provider is not approval-supported until its native blocking and response path is proven.

## Alternatives Considered

- Provider-specific logic in API routes: rejected due to coupling.
- Generic event scraping: rejected as fragile and insufficient for reliable authorization.

## Diagram (Mermaid)

```mermaid
flowchart LR
    P1[Provider A] <--> A1[Adapter A]
    P2[Provider B] <--> A2[Adapter B]
    A1 --> CORE[Core Contract]
    A2 --> CORE
    CORE --> APPROVAL[Approval Use Case]
```
