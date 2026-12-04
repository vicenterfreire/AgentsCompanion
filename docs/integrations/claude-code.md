# Integration: Claude Code

- **Status:** planned; validate against current official documentation and installed version.
- **Target capability:** approval interception and response.

## Investigation

Evaluate the official Claude Code hook mechanism for permission requests, including the `PermissionRequest` event and its supported decision output.

## Proof-of-concept requirements

1. Record exact Claude Code version and operating system.
2. Configure a minimal hook that receives a permission request.
3. Normalize tool name, input, session identity and working directory where available.
4. Send request to Agent Monitor.
5. Keep the native operation blocked while awaiting a decision, within documented hook constraints.
6. Return allow/deny using the documented response schema.
7. Verify allow executes the original operation.
8. Verify deny prevents it.
9. Verify timeout, server unavailable and malformed response fail closed.
10. Document limitations and reproducible setup.

## Acceptance

Only mark `approval_supported` after all proof-of-concept requirements pass. Do not assume every permission category is covered by the same hook.
