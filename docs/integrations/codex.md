# Integration: OpenAI Codex

- **Status:** research planned.
- **Target capability:** lifecycle events and approval flow through a supported Codex protocol.

## Investigation

Evaluate the official Codex App Server protocol and the exact approval request/response lifecycle supported by the installed Codex product/version.

## Proof-of-concept requirements

- Identify the exact Codex surface and version.
- Document transport and message framing.
- Identify session/thread and approval identifiers.
- Verify the server can observe the request.
- Verify the operation remains blocked until a decision.
- Verify allow and deny are returned through the native protocol.
- Verify reconnect, cancellation and timeout semantics.
- Add contract and end-to-end tests.

Do not assume that a protocol event alone proves approval support.
