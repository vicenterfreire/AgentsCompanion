# Security Requirements

## 1. Threat model

The server can influence whether an AI agent is allowed to execute an operation. Treat approval decisions as security-sensitive. The local network is not inherently trusted.

## 2. Network exposure

- Bind to loopback or an explicitly selected private LAN interface; never bind to all interfaces by default.
- Do not configure router port forwarding.
- Do not expose the service to the public internet.
- Display the selected listening address and network scope.
- Document Windows Firewall requirements.
- Reassess transport encryption before supporting untrusted networks.

## 3. Device pairing and authentication

- Pairing must require a short-lived, single-use code or equivalent out-of-band confirmation.
- Pairing must be initiated/confirmed locally on the PC.
- Issue a revocable device token with sufficient entropy.
- Store the token using a platform-appropriate secure mechanism. On Android, use the platform secure-storage facility. In browsers, prefer an HttpOnly/SameSite cookie or a short-lived in-memory token; do not keep long-lived tokens in `localStorage` by default.
- Do not put long-lived tokens in URLs or logs.
- Authenticate REST and WebSocket connections.
- Rate-limit failed pairing/authentication attempts.

## 4. Approval integrity

- Use unguessable request identifiers.
- Bind a decision to the exact pending approval ID.
- Enforce atomic, one-time state transitions.
- Record who/which paired device made the decision.
- Record decision timestamp and optional reason.
- Reject expired/cancelled requests.
- Never convert timeout, error, missing response or disconnect into approval.
- Separate decision state from delivery state.
- Do not accept arbitrary shell commands or free-form execution instructions from the client.

## 5. Data minimization

- Do not store agent credentials.
- Avoid persisting secrets in tool arguments.
- Define redaction rules for environment variables, tokens, passwords and key material.
- Keep logs concise and avoid full sensitive payloads.
- Provide a retention policy for event history before release.

## 6. Failure handling

- If backend is unavailable, adapter must fail closed where the underlying integration supports it.
- If adapter cannot deliver a recorded decision, surface `delivery_failed`; do not claim the agent received it.
- If server restarts, reconcile pending requests with the adapter where possible; otherwise expire/cancel safely.
- Never report an operation as approved merely because the client sent a request.

## 7. Security acceptance tests

- Unauthenticated REST request rejected.
- Unauthenticated WebSocket rejected.
- Invalid/replayed pairing code rejected.
- Duplicate decision idempotent.
- Conflicting decision rejected.
- Expired request cannot be approved.
- Request ID from another session cannot alter a different request.
- No secret values appear in logs.
