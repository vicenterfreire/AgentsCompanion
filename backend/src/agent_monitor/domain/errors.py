"""Domain-level exceptions.

These exceptions represent business-rule violations and must not depend on
FastAPI, SQLite or any agent SDK.
"""

from __future__ import annotations

from datetime import datetime
from uuid import UUID


class DomainError(Exception):
    """Base class for domain rule violations."""


class InvalidStateTransition(DomainError):
    """Raised when an entity transition is not allowed from its current state."""


class InvalidApprovalRequest(DomainError):
    """Raised when an approval request violates an invariant."""


class ApprovalExpired(DomainError):
    """Raised when a decision is attempted after the approval deadline."""

    def __init__(self, approval_id: UUID, expired_at: datetime) -> None:
        super().__init__(
            f"approval {approval_id} expired at {expired_at.isoformat()} and cannot be decided"
        )
        self.approval_id = approval_id
        self.expired_at = expired_at


class ConflictingDecision(DomainError):
    """Raised when a different decision is attempted after the first one."""

    def __init__(self, approval_id: UUID, existing: object, attempted: object) -> None:
        super().__init__(
            f"approval {approval_id} already has decision {existing!r}; "
            f"cannot apply {attempted!r}"
        )
        self.approval_id = approval_id
        self.existing = existing
        self.attempted = attempted
