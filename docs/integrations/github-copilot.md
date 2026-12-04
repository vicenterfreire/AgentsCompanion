# Integration: GitHub Copilot

- **Status:** not verified.
- **Target capability:** investigate each product surface separately.

## Scope warning

GitHub Copilot includes multiple surfaces (for example CLI, IDE extensions and other experiences). Capabilities in one surface must not be generalized to another.

## Investigation questions

- Which exact Copilot surface and version is targeted?
- Does that surface expose documented permission hooks?
- Can a hook block execution pending an external response?
- Can it return a decision to the original tool?
- What session and operation identifiers are available?
- What are timeout and failure semantics?

## Outcome

Document each surface separately. Only mark `approval_supported` after a reproducible end-to-end test; otherwise classify it as monitoring-only, unsupported or not verified.
