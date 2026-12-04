# ADR-0007: Web-First Client for the MVP

- **Status:** Accepted
- **Date:** 2026-12-04

## Context

The approved MVP client stack is Flutter. The original plan put an Android application first, but the current Windows environment has an incomplete Android toolchain, and the user wants a simple, lightweight monitoring UI before building the Android app. The backend already exposes REST and WebSocket interfaces.

A browser client can be developed and tested on the same PC with Edge, and can later be opened from a phone browser on the local network after pairing and firewall configuration. This ADR narrows the client context in ADR-0003 and ADR-0006 to a browser client for the MVP; it does not change their transport or security decisions.

## Decision

Build the MVP client as a **Flutter Web application**, used through a browser, **before** the Android application. Keep one Flutter client codebase so the Android target can be added later without introducing a second UI framework.

The web client uses the same authenticated REST/WebSocket contract defined in ADR-0003 and ADR-0006. It is a view over authoritative backend state, not a source of truth. Android remains planned as a post-MVP phase; it is not removed from the roadmap.

## Consequences

- Android SDK, emulator, licenses and device availability are not blockers for the first usable MVP.
- The first UI can be developed and tested locally with Edge on Windows.
- Browser-specific authentication and token storage must be decided before UI implementation; long-lived tokens must not be placed in URLs or logs.
- Flutter Web bundle and runtime overhead must be acceptable for a local monitoring UI. If it is not, revisit the client technology with a new ADR.
- The web client must fetch authoritative state over REST after connecting or reconnecting, as defined in ADR-0003.
- Requirements, roadmap and feature documents must identify the web client as the MVP client and Android as a later phase.

## Alternatives Considered

- **Android first:** rejected for the MVP because the Android toolchain is incomplete and the user prefers a web client first.
- **Separate lightweight HTML/JS client:** could produce a smaller bundle, but would create a second client stack and duplicate UI work. Revisit only if Flutter Web overhead is unacceptable.
- **Server-rendered HTML with FastAPI templates:** rejected for now because it diverges from the approved Flutter client and does not reuse the future Android codebase.

## Diagram (Mermaid)

```mermaid
flowchart LR
    BROWSER[Browser - Flutter Web] -->|REST + WebSocket| SERVER[Agent Monitor Backend]
    SERVER --> DB[(SQLite)]
    ANDROID[Android App - post-MVP] -.->|same Flutter client codebase| SERVER
```
