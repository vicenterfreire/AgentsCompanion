# ADR-0005: Durable Fail-Closed Approval Lifecycle

- **Status:** Accepted
- **Date:** 2026-12-04

## Context

Approvals authorize potentially consequential tool operations. Duplicate, late or ambiguous decisions must not accidentally grant permission.

## Decision

Persist each request before notifying clients. Allow one atomic transition from `pending` to `approved`, `rejected`, `expired` or `cancelled`. Same-decision retries are idempotent; conflicting decisions fail. Timeout and failures never approve. Track decision state separately from delivery state.

## Consequences

- Requires transactional state transitions.
- Requires explicit timeout and recovery behavior.
- Adapter delivery failure must be visible.
- Pending requests after restart require reconciliation or safe expiration/cancellation.

## Alternatives Considered

- In-memory approval state: rejected because restart loses critical state.
- Last-write-wins decisions: rejected because conflicting responses are unsafe.
- Auto-approve on timeout: rejected as unsafe.

## Diagram (Mermaid)

```mermaid
stateDiagram-v2
    [*] --> pending
    pending --> approved
    pending --> rejected
    pending --> expired
    pending --> cancelled
```
