# Integration Strategy

## Adapter capability levels

Every provider integration must declare capabilities independently:

- `lifecycle_events`: receives session/activity events.
- `approval_interception`: can block an operation pending decision.
- `approval_response`: can deliver allow/deny to the original tool.
- `session_identity`: exposes stable session identity.
- `recovery`: can reconcile pending requests after reconnect/restart.

Support levels:
- `approval_supported`: interception and response proven end-to-end.
- `monitoring_only`: events can be observed, but remote approval is not proven.
- `unsupported`: no supported reliable mechanism identified.
- `not_verified`: research or proof of concept incomplete.

## Required research record

For each integration record:
- Exact product and surface (CLI, IDE, extension, app).
- Product version and OS.
- Official documentation URL and date checked.
- Hook/protocol name and input/output contract.
- Whether operation blocks while awaiting decision.
- Timeout behavior.
- Error/disconnect behavior.
- Whether decision response is synchronous or asynchronous.
- Test procedure and evidence.
- Known limitations.

## Non-negotiable rule

Do not use terminal text scraping or UI automation as the authoritative approval mechanism when a supported API/hook exists. Do not claim approval support until the native tool is proven to remain blocked and then execute or deny according to the human decision delivered by the client.
