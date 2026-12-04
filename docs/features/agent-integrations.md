# Feature: Agent Integrations

## 1. Overview

Provide isolated adapters for supported agent tools. Each adapter translates native events and approval requests into Agent Monitor contracts and delivers decisions through the native mechanism.

## 2. User value / problem solved

Different agent tools expose different lifecycle and permission APIs. Adapters prevent provider-specific protocols from leaking into the core.

## 3. Scope

### In
- Adapter contract.
- Claude Code first real integration.
- Simulated adapter for automated tests.
- Capability declaration per integration.
- Integration-specific documentation and contract tests.

### Out
- Terminal scraping as a primary integration.
- UI automation as a primary integration.
- Unsupported private APIs.
- Claiming approval support based only on event visibility.

## 4. Dependencies

- Core Server.
- Accepted adapter architecture ADR.
- Official documentation and a pinned tested version for each provider.

## 5. Task breakdown

1. Define minimal adapter contract from the first real integration.
2. Build a simulated adapter for core tests.
3. Research Claude Code hook contract and supported version.
4. Implement Claude Code adapter and end-to-end tests.
5. Research Codex App Server protocol.
6. Research Gemini CLI hooks.
7. Research Cursor extension/agent permission mechanisms.
8. Research GitHub Copilot product surface and permission hooks.
9. Record support level for each: `approval_supported`, `monitoring_only`, `unsupported`, or `not_verified`.

## 6. Acceptance criteria

- Provider-specific code remains outside domain.
- Adapter reports its capabilities explicitly.
- Approval support requires proof that execution is blocked until a decision and that allow/deny is delivered correctly.
- Unsupported capabilities are visible and documented.
- Each adapter has contract tests and a reproducible integration test.

## 7. Mermaid diagrams

```mermaid
flowchart LR
    NATIVE[Native Agent Protocol] <--> ADAPTER[Provider Adapter]
    ADAPTER <--> PORT[Core Adapter Contract]
    PORT <--> USE[Application Use Cases]
    USE <--> APPROVAL[Approval Manager]
```

```mermaid
sequenceDiagram
    participant Tool as Agent Tool
    participant Adapter
    participant Core
    participant Human as Client User
    Tool->>Adapter: permission request
    Adapter->>Core: normalized approval request
    Core->>Human: pending approval
    Human->>Core: allow or deny
    Core->>Adapter: recorded decision
    Adapter->>Tool: native protocol response
```
