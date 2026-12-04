"""Session entities and state transitions."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from uuid import UUID, uuid4

from agent_monitor.domain.errors import InvalidStateTransition
from agent_monitor.domain.utc import require_utc


class SessionStatus(str, Enum):
    """Known functional states reported for an agent session."""

    STARTING = "starting"
    RUNNING = "running"
    WAITING_APPROVAL = "waiting_approval"
    COMPLETED = "completed"
    FAILED = "failed"
    UNKNOWN = "unknown"


_ALLOWED_TRANSITIONS: dict[SessionStatus, frozenset[SessionStatus]] = {
    SessionStatus.STARTING: frozenset(
        {
            SessionStatus.RUNNING,
            SessionStatus.COMPLETED,
            SessionStatus.FAILED,
            SessionStatus.UNKNOWN,
        }
    ),
    SessionStatus.RUNNING: frozenset(
        {
            SessionStatus.WAITING_APPROVAL,
            SessionStatus.COMPLETED,
            SessionStatus.FAILED,
            SessionStatus.UNKNOWN,
        }
    ),
    SessionStatus.WAITING_APPROVAL: frozenset(
        {
            SessionStatus.RUNNING,
            SessionStatus.COMPLETED,
            SessionStatus.FAILED,
            SessionStatus.UNKNOWN,
        }
    ),
    SessionStatus.COMPLETED: frozenset(),
    SessionStatus.FAILED: frozenset(),
    SessionStatus.UNKNOWN: frozenset(
        {
            SessionStatus.STARTING,
            SessionStatus.RUNNING,
            SessionStatus.WAITING_APPROVAL,
            SessionStatus.COMPLETED,
            SessionStatus.FAILED,
        }
    ),
}


@dataclass(slots=True)
class Session:
    """A known agent session and its last reported state."""

    agent_id: UUID
    created_at: datetime
    id: UUID = field(default_factory=uuid4)
    external_id: str | None = None
    status: SessionStatus = SessionStatus.STARTING
    updated_at: datetime | None = None
    last_activity_at: datetime | None = None
    current_approval_id: UUID | None = None

    def __post_init__(self) -> None:
        self.created_at = require_utc(self.created_at)
        self.updated_at = require_utc(self.updated_at or self.created_at)

        if self.last_activity_at is not None:
            self.last_activity_at = require_utc(self.last_activity_at)

        self.status = SessionStatus(self.status)

        if self.external_id is not None:
            self.external_id = self.external_id.strip() or None

    def transition_to(self, new_status: SessionStatus | str, *, at: datetime) -> bool:
        """Apply a validated state transition and return whether it changed."""
        at = require_utc(at)
        new_status = SessionStatus(new_status)

        if new_status is self.status:
            self.updated_at = at
            return False

        if new_status not in _ALLOWED_TRANSITIONS[self.status]:
            raise InvalidStateTransition(
                f"session cannot transition from {self.status.value} to {new_status.value}"
            )

        if self.status is SessionStatus.WAITING_APPROVAL:
            self.current_approval_id = None

        self.status = new_status
        self.updated_at = at

        if new_status in {SessionStatus.COMPLETED, SessionStatus.FAILED}:
            self.current_approval_id = None

        return True

    def wait_for_approval(self, approval_id: UUID, *, at: datetime) -> None:
        """Move to ``waiting_approval`` and bind the pending approval."""
        if self.status not in {SessionStatus.RUNNING, SessionStatus.WAITING_APPROVAL}:
            raise InvalidStateTransition(
                f"session cannot wait for approval from {self.status.value}"
            )

        self.transition_to(SessionStatus.WAITING_APPROVAL, at=at)
        self.current_approval_id = approval_id
        self.updated_at = require_utc(at)

    def resume(self, *, at: datetime) -> None:
        """Return to ``running`` after the current approval is resolved."""
        if self.status is not SessionStatus.WAITING_APPROVAL:
            raise InvalidStateTransition(
                f"session cannot resume from {self.status.value}"
            )

        self.transition_to(SessionStatus.RUNNING, at=at)

    def mark_activity(self, *, at: datetime) -> None:
        """Record activity without changing the functional state."""
        at = require_utc(at)
        self.last_activity_at = at
        self.updated_at = at
