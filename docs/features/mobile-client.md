# Feature: Mobile Client (post-MVP)

- **Status:** post-MVP. The MVP uses the Flutter Web client defined in [web-client.md](web-client.md) and ADR-0007.

## 1. Overview

Build a Flutter Android application that pairs with one local Agent Monitor server and displays sessions, activity and pending approvals. This feature is planned after the web-first MVP and reuses the same Flutter client codebase where practical.

## 2. User value / problem solved

The user can monitor agents and make permission decisions without returning to the PC.

## 3. Scope

### In
- Server address configuration.
- Secure device pairing.
- Dashboard.
- Agent/session details.
- Pending approval inbox and detail.
- Approve/reject actions.
- WebSocket updates.
- Reconnect and REST resynchronization.
- Connection and stale-data indicators.

### Out
- Push notifications when the app is terminated.
- Remote internet access.
- Multi-server management.
- Agent chat or arbitrary commands.
- Process pause/resume.

## 4. Dependencies

- Core Server REST/WebSocket contract.
- Device pairing/authentication.
- Approval lifecycle.

## 5. Task breakdown

1. Create Flutter project and baseline tests.
2. Implement server configuration.
3. Implement pairing and secure token storage.
4. Implement API client.
5. Implement WebSocket client and reconnect strategy.
6. Implement dashboard and session views.
7. Implement approval inbox and detail.
8. Implement decision confirmation and error states.
9. Implement history view.
10. Add widget and integration tests.

## 6. Acceptance criteria

- Pairing requires local confirmation.
- App never displays a stale connection as online.
- Pending approvals load from REST on startup/reconnect.
- A decision is sent once logically and safely retried.
- UI distinguishes pending, decided, expired and delivery failure.
- User sees confirmation based on server response, not optimistic assumption.
- Tokens use secure platform storage.

## 7. Mermaid diagrams

```mermaid
flowchart TB
    UI[Flutter UI] --> STATE[Feature State]
    STATE --> API[REST Client]
    STATE --> WS[WebSocket Client]
    API --> SERVER[Agent Monitor Server]
    WS <--> SERVER
```

```mermaid
sequenceDiagram
    participant App
    participant API
    participant WS
    App->>API: authenticate and fetch snapshot
    API-->>App: agents, sessions, pending approvals
    App->>WS: connect authenticated
    WS-->>App: live events
    App->>API: submit decision
    API-->>App: authoritative decision state
```
