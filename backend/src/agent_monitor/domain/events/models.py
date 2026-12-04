"""Immutable domain events used by the application layer."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from types import MappingProxyType
from typing import Mapping
from uuid import UUID, uuid4

from agent_monitor.domain.utc import require_utc


class EventType(str, Enum):
    """Event names aligned with the initial API contract."""

    AGENT_REGISTERED = "agent.registered"
    AGENT_STATUS_CHANGED = "agent.status_changed"
    SESSION_STARTED = "session.started"
    SESSION_UPDATED = "session.updated"
    SESSION_COMPLETED = "session.completed"
    APPROVAL_CREATED = "approval.created"
    APPROVAL_DECIDED = "approval.decided"
    APPROVAL_EXPIRED = "approval.expired"
    AGENT_ERROR = "agent.error"


@dataclass(frozen=True, slots=True)
class DomainEvent:
    """A domain event with an immutable payload snapshot."""

    event_type: EventType
    occurred_at: datetime
    data: Mapping[str, object] = field(default_factory=dict)
    event_id: UUID = field(default_factory=uuid4)

    def __post_init__(self) -> None:
        object.__setattr__(self, "event_type", EventType(self.event_type))
        object.__setattr__(self, "occurred_at", require_utc(self.occurred_at))
        object.__setattr__(self, "data", MappingProxyType(dict(self.data)))
