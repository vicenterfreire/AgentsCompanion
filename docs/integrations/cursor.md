# Integration: Cursor

- **Status:** not verified.
- **Target capability:** investigate supported agent hooks, extension APIs or permission mechanisms.

## Investigation questions

- Which exact Cursor product surface and version is targeted?
- Is there a documented pre-execution permission interception point?
- Can that point block execution while waiting for a remote decision?
- Can it return allow/deny to the original operation?
- Is session identity available?
- What happens on timeout, disconnect or extension failure?

## Outcome

Classify as `approval_supported`, `monitoring_only` or `unsupported` only after a reproducible proof of concept. Do not scrape UI prompts as a substitute for a supported contract.
