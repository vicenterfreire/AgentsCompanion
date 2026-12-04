# ADR-0003: REST for Queries and Decisions, WebSocket for Events

- **Status:** Accepted
- **Date:** 2026-12-04

## Context

The mobile client needs snapshots, durable decision commands and low-latency updates.

## Decision

Use REST for queries and approval decisions. Use authenticated WebSocket for server-pushed events. REST remains authoritative; clients fetch a fresh snapshot after connecting or reconnecting.

## Consequences

- Clear request/response semantics for critical decisions.
- WebSocket messages can be missed; reconnect must trigger REST synchronization.
- Event envelopes need stable IDs and timestamps.
- Do not treat WebSocket delivery as durable storage.

## Alternatives Considered

- Polling only: simpler but less responsive.
- WebSocket for all operations: mixes command semantics with event delivery and complicates retries.

## Diagram (Mermaid)

```mermaid
flowchart TB
    APP[Flutter App] -->|GET/POST| REST[REST API]
    APP <-->|events| WS[WebSocket]
    REST --> CORE[Application Core]
    WS --> CORE
```
