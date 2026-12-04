# API Contract — v1

- **Status:** Initial contract; refine through implementation and tests.
- **MVP client:** Flutter Web (ADR-0007); Android is post-MVP.
- **Base path:** `/api/v1`
- **Transport:** HTTP JSON; WebSocket for server events.
- **Authentication:** required for all endpoints except a narrowly scoped pairing bootstrap endpoint, if approved in the security design.

## 1. Agents and sessions

| Method | Path | Purpose |
|---|---|---|
| GET | `/agents` | List registered agents |
| GET | `/agents/{agent_id}` | Agent details and capabilities |
| GET | `/agents/{agent_id}/sessions` | Sessions for agent |
| GET | `/sessions` | List sessions |
| GET | `/sessions/{session_id}` | Session details |
| GET | `/sessions/{session_id}/events` | Session event history |

## 2. Approvals

| Method | Path | Purpose |
|---|---|---|
| GET | `/approvals` | List approvals |
| GET | `/approvals/pending` | List pending approvals |
| GET | `/approvals/{approval_id}` | Approval details |
| POST | `/approvals/{approval_id}/decision` | Submit decision |

Request body:

```json
{
  "decision": "approved",
  "reason": null
}
```

Allowed decisions: `approved`, `rejected`.

The endpoint must enforce an atomic state transition. Repeating the same decision returns the recorded result. A conflicting decision returns HTTP 409. Expired, cancelled or otherwise non-pending requests cannot be decided.

## 3. Health

| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Process health; do not expose secrets or internal paths |

## 4. WebSocket

- **Path:** `/ws`
- **Authentication:** required.
- **Purpose:** server-to-client event delivery and connection lifecycle.
- **Reliability:** WebSocket delivery is not the source of truth. On connect/reconnect, the client must fetch authoritative state over REST.

Event envelope:

```json
{
  "event": "approval.created",
  "event_id": "uuid",
  "occurred_at": "2026-12-04T12:00:00Z",
  "data": {
    "approval_id": "uuid",
    "agent_id": "uuid",
    "session_id": "uuid",
    "tool_name": "Bash",
    "status": "pending"
  }
}
```

Initial event names:
- `agent.registered`
- `agent.status_changed`
- `session.started`
- `session.updated`
- `session.completed`
- `approval.created`
- `approval.decided`
- `approval.expired`
- `agent.error`

## 5. Error semantics

Use consistent JSON error responses. At minimum:
- `400` invalid request;
- `401` unauthenticated;
- `403` authenticated but unauthorized;
- `404` resource not found;
- `409` invalid state transition/conflicting decision;
- `422` validation failure;
- `500` unexpected server failure.

Do not leak stack traces, tokens, or secrets to clients.
