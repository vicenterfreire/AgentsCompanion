from __future__ import annotations

from datetime import datetime

import pytest

from agent_monitor.domain.agents import Agent, AgentKind
from agent_monitor.domain.events import DomainEvent, EventType


def test_agent_normalizes_name_and_time(t0):
    agent = Agent(name="  Claude Code  ", kind=AgentKind.CLAUDE_CODE, created_at=t0)

    assert agent.name == "Claude Code"
    assert agent.kind is AgentKind.CLAUDE_CODE
    assert agent.created_at.tzinfo is not None


def test_agent_rejects_empty_name(t0):
    with pytest.raises(ValueError):
        Agent(name="   ", kind=AgentKind.SIMULATED, created_at=t0)


def test_event_copies_payload_and_is_immutable(t0):
    payload = {"approval_id": "abc"}
    event = DomainEvent(event_type=EventType.APPROVAL_CREATED, occurred_at=t0, data=payload)
    payload["approval_id"] = "changed"

    assert event.data["approval_id"] == "abc"
    with pytest.raises(TypeError):
        event.data["approval_id"] = "mutated"  # type: ignore[index]


def test_event_rejects_naive_datetime():
    with pytest.raises(ValueError):
        DomainEvent(
            event_type=EventType.SESSION_STARTED,
            occurred_at=datetime(2026, 1, 1, 12, 0),
        )
