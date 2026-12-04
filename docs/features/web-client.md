# Feature: Web Client

## 1. Overview

Build the MVP client as a Flutter Web application that connects to one local Agent Monitor server and displays agent sessions, activity and pending approvals in a browser. The same Flutter codebase is intended to target Android after the MVP, as decided in ADR-0007.

## 2. User value / problem solved

The user can monitor agents and make permission decisions from a browser without installing an Android app or completing the Android toolchain. This keeps the first usable MVP simple and testable on the existing Windows environment.

## 3. Scope (in / out)

### In

- Browser target for the MVP, initially tested with Edge on Windows.
- Server address configuration.
- Pairing and authentication adapted to the browser.
- Dashboard with agents and sessions.
- Session details and recent activity.
- Pending approval inbox and approval detail.
- Approve/reject actions with authoritative server confirmation.
- WebSocket updates with reconnect and REST resynchronization.
- Connection and stale-data indicators.
- History view for events and decisions.
- Browser-safe token handling.

### Out

- Native Android application in this phase (post-MVP).
- Push notifications when the browser is closed.
- Access from the public internet or VPN.
- Multi-server management.
- Agent chat or arbitrary command execution.
- Process pause/resume/termination.
- A second non-Flutter client stack.

## 4. Dependencies

- Core Server REST/WebSocket contract.
- Pairing and authentication design adapted for a browser client.
- Approval lifecycle and delivery-state model.
- Flutter Web toolchain and a supported browser (Edge is available locally).
- ADR-0007 (web-first client) and ADR-0003 (REST/WebSocket).

## 5. Task breakdown (minor tasks)

1. Decide browser authentication/token storage and update the security design.
2. Scaffold the Flutter client project under `client/` and baseline tests.
3. Implement server address configuration and connection test.
4. Implement pairing and authenticated session handling.
5. Implement the REST API client.
6. Implement the WebSocket client, reconnect and REST resynchronization.
7. Implement dashboard and session views.
8. Implement approval inbox and approval detail.
9. Implement decision confirmation, conflict and error states.
10. Implement event and decision history.
11. Add widget and integration tests.
12. Update `CONTEXT.md`, `CODE_INDEX.md` and docs.

## 6. Acceptance criteria

- Pairing requires local confirmation.
- The app never displays a stale connection as online.
- Pending approvals load from REST on startup/reconnect.
- A decision is sent once logically and safely retried.
- UI distinguishes pending, decided, expired and delivery failure.
- User sees confirmation based on the server response, not an optimistic assumption.
- Long-lived tokens are not placed in URLs or logs.
- Token storage choice is documented and appropriate for a browser.
- Flutter Web builds and runs locally with the documented commands.

## 7. Mermaid diagrams

### Architecture

```mermaid
flowchart TB
    UI[Flutter Web UI] --> STATE[Feature State]
    STATE --> API[REST Client]
    STATE --> WS[WebSocket Client]
    API --> SERVER[Agent Monitor Server]
    WS <--> SERVER
```

### Flow

```mermaid
sequenceDiagram
    participant App as Browser App
    participant API as REST API
    participant WS as WebSocket
    App->>API: authenticate and fetch snapshot
    API-->>App: agents, sessions, pending approvals
    App->>WS: connect authenticated
    WS-->>App: live events
    App->>API: submit decision
    API-->>App: authoritative decision state
```
