# Feature: Core Server

- **Status:** domínio implementado e testado (TASK-002); persistência, API e WebSocket pendentes.

## 1. Overview

Implement the local backend that owns agent/session state, approval lifecycle, persistence and client communication.

## 2. User value / problem solved

The web client (MVP) and the future Android client need one reliable local source of truth for agent activity and human approval decisions.

## 3. Scope

### In
- Domain models and application use cases.
- SQLite persistence.
- REST API.
- WebSocket event publication.
- Device authentication integration.
- Approval expiration and recovery.
- Automated tests.

### Out
- Real agent integrations in this feature.
- Client UI (web MVP; Android post-MVP).
- Cloud services or message brokers.
- Arbitrary process control.

## 4. Dependencies

- Accepted architecture ADRs.
- Python/FastAPI environment.
- SQLite.
- Security requirements.

## 5. Task breakdown

1. Define domain entities, enums and invariants.
2. Implement approval state transitions and unit tests.
3. Implement agent/session/event use cases.
4. Implement SQLite schema and repositories.
5. Implement REST routes and API tests.
6. Implement authenticated WebSocket event delivery.
7. Implement reconnect synchronization contract.
8. Implement expiration/recovery behavior.
9. Update `CODE_INDEX.md`, `CONTEXT.md` and docs.

## 6. Acceptance criteria

- Approval is persisted before notification.
- Exactly one decision wins under concurrent requests.
- Same decision retry is idempotent.
- Conflicting decision returns conflict.
- Timeout never approves.
- Restart does not silently approve pending requests.
- WebSocket reconnect is followed by REST synchronization.
- Automated tests cover critical transitions and failure cases.

## 7. Mermaid diagrams

### Architecture

```mermaid
flowchart TB
    ROUTES[REST Routes] --> USE[Application Use Cases]
    SOCKET[WebSocket Gateway] --> USE
    ADAPTER[Agent Adapter] --> USE
    USE --> DOMAIN[Domain Rules]
    USE --> REPO[Repository Interfaces]
    REPO --> SQLITE[(SQLite)]
```

### Approval flow

```mermaid
stateDiagram-v2
    [*] --> pending
    pending --> approved
    pending --> rejected
    pending --> expired
    pending --> cancelled
    approved --> [*]
    rejected --> [*]
    expired --> [*]
    cancelled --> [*]
```
