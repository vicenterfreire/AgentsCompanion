# ADR-0006: Local Network Security and Device Pairing

- **Status:** Accepted
- **Date:** 2026-12-04

## Context

The mobile client connects over Wi-Fi, but local networks may contain untrusted devices. Approval endpoints are security-sensitive.

## Decision

Require explicit device pairing and authentication for REST and WebSocket. Bind only to loopback or an explicitly selected private LAN interface. Do not expose the service to the public internet or configure port forwarding in the MVP.

## Consequences

- Pairing UX and token revocation are required.
- Windows Firewall setup must be documented.
- LAN transport encryption and threat assumptions must be reviewed before use on untrusted networks.
- Device tokens must be stored securely on mobile and never logged.

## Alternatives Considered

- No authentication because the server is local: rejected.
- Bind to all interfaces: rejected due to unnecessary exposure.
- Cloud relay: outside MVP scope.

## Diagram (Mermaid)

```mermaid
flowchart LR
    PC[Local PC] --> SERVER[Agent Monitor]
    PHONE[Paired Mobile] -->|Authenticated Wi-Fi| SERVER
    UNKNOWN[Unpaired Device] -->|Denied| SERVER
```
