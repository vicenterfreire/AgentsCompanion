"""Approval entity and fail-closed lifecycle rules."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from threading import RLock
from uuid import UUID, uuid4

from agent_monitor.domain.errors import (
    ApprovalExpired,
    ConflictingDecision,
    InvalidApprovalRequest,
    InvalidStateTransition,
)
from agent_monitor.domain.utc import require_utc


class ApprovalStatus(str, Enum):
    """Decision lifecycle of an approval request."""

    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    EXPIRED = "expired"
    CANCELLED = "cancelled"


class Decision(str, Enum):
    """Human decisions accepted for a pending approval."""

    APPROVED = "approved"
    REJECTED = "rejected"


class DeliveryStatus(str, Enum):
    """Delivery lifecycle, tracked separately from the decision."""

    NOT_APPLICABLE = "not_applicable"
    PENDING_DELIVERY = "pending_delivery"
    DELIVERED = "delivered"
    DELIVERY_FAILED = "delivery_failed"


@dataclass(slots=True)
class Approval:
    """A request for human authorization of an agent operation.

    The entity protects its own state with an in-process lock. This is enough
    for a single-process MVP and for domain tests; the persistence layer in a
    later task must still enforce atomic transitions transactionally.
    """

    session_id: UUID
    agent_id: UUID
    tool_name: str
    summary: str
    created_at: datetime
    expires_at: datetime
    id: UUID = field(default_factory=uuid4)
    external_id: str | None = None
    status: ApprovalStatus = ApprovalStatus.PENDING
    decision: Decision | None = None
    delivery_status: DeliveryStatus = DeliveryStatus.NOT_APPLICABLE
    resolved_at: datetime | None = None
    decided_by: str | None = None
    reason: str | None = None
    _lock: RLock = field(default_factory=RLock, init=False, repr=False, compare=False)

    def __post_init__(self) -> None:
        self.tool_name = self.tool_name.strip()
        if not self.tool_name:
            raise InvalidApprovalRequest("tool_name must not be empty")

        self.summary = self.summary.strip()
        if not self.summary:
            raise InvalidApprovalRequest("summary must not be empty")

        self.created_at = require_utc(self.created_at)
        self.expires_at = require_utc(self.expires_at)
        if self.expires_at <= self.created_at:
            raise InvalidApprovalRequest("expires_at must be after created_at")

        self.status = ApprovalStatus(self.status)
        if self.decision is not None:
            self.decision = Decision(self.decision)
        self.delivery_status = DeliveryStatus(self.delivery_status)

        if self.resolved_at is not None:
            self.resolved_at = require_utc(self.resolved_at)
        if self.external_id is not None:
            self.external_id = self.external_id.strip() or None
        if self.decided_by is not None:
            self.decided_by = self.decided_by.strip() or None
        if self.reason is not None:
            self.reason = self.reason.strip() or None

        self._validate_consistency()

    @classmethod
    def create(
        cls,
        *,
        session_id: UUID,
        agent_id: UUID,
        tool_name: str,
        summary: str,
        created_at: datetime,
        expires_at: datetime,
        external_id: str | None = None,
    ) -> Approval:
        """Create a new pending approval request."""
        return cls(
            session_id=session_id,
            agent_id=agent_id,
            tool_name=tool_name,
            summary=summary,
            created_at=created_at,
            expires_at=expires_at,
            external_id=external_id,
        )

    @property
    def is_pending(self) -> bool:
        return self.status is ApprovalStatus.PENDING

    @property
    def is_terminal(self) -> bool:
        return self.status is not ApprovalStatus.PENDING

    def decide(
        self,
        decision: Decision | str,
        *,
        at: datetime,
        decided_by: str,
        reason: str | None = None,
    ) -> bool:
        """Apply a human decision exactly once.

        Returns ``True`` when the decision changed the state and ``False`` for
        an idempotent retry of the same decision. A different decision after
        the first one raises :class:`ConflictingDecision`.
        """
        decision = Decision(decision)
        at = require_utc(at)

        decided_by = decided_by.strip()
        if not decided_by:
            raise InvalidApprovalRequest("decided_by must not be empty")

        reason = reason.strip() if reason is not None else None
        if reason == "":
            reason = None

        with self._lock:
            if self.status in {ApprovalStatus.APPROVED, ApprovalStatus.REJECTED}:
                if self.decision is decision:
                    return False
                raise ConflictingDecision(self.id, self.decision, decision)

            if self.status is ApprovalStatus.EXPIRED:
                raise ApprovalExpired(self.id, self.expires_at)

            if self.status is ApprovalStatus.CANCELLED:
                raise InvalidStateTransition("cancelled approval cannot receive a decision")

            if at >= self.expires_at:
                self.status = ApprovalStatus.EXPIRED
                self.resolved_at = at
                self.delivery_status = DeliveryStatus.NOT_APPLICABLE
                raise ApprovalExpired(self.id, self.expires_at)

            self.status = (
                ApprovalStatus.APPROVED
                if decision is Decision.APPROVED
                else ApprovalStatus.REJECTED
            )
            self.decision = decision
            self.resolved_at = at
            self.decided_by = decided_by
            self.reason = reason
            self.delivery_status = DeliveryStatus.PENDING_DELIVERY
            return True

    def expire(self, *, at: datetime) -> bool:
        """Expire a pending approval after its deadline.

        Returns ``True`` when the state changed and ``False`` when it was
        already expired. Expiration is never an approval.
        """
        at = require_utc(at)

        with self._lock:
            if self.status is ApprovalStatus.EXPIRED:
                return False

            if self.status is not ApprovalStatus.PENDING:
                raise InvalidStateTransition(
                    f"cannot expire approval in status {self.status.value}"
                )

            if at < self.expires_at:
                raise InvalidStateTransition("approval deadline has not been reached")

            self.status = ApprovalStatus.EXPIRED
            self.resolved_at = at
            self.delivery_status = DeliveryStatus.NOT_APPLICABLE
            return True

    def cancel(self, *, at: datetime, reason: str | None = None) -> bool:
        """Cancel a pending approval without granting permission."""
        at = require_utc(at)
        reason = reason.strip() if reason is not None else None
        if reason == "":
            reason = None

        with self._lock:
            if self.status is ApprovalStatus.CANCELLED:
                return False

            if self.status is not ApprovalStatus.PENDING:
                raise InvalidStateTransition(
                    f"cannot cancel approval in status {self.status.value}"
                )

            if at >= self.expires_at:
                self.status = ApprovalStatus.EXPIRED
                self.resolved_at = at
                self.delivery_status = DeliveryStatus.NOT_APPLICABLE
                raise ApprovalExpired(self.id, self.expires_at)

            self.status = ApprovalStatus.CANCELLED
            self.resolved_at = at
            self.reason = reason
            self.delivery_status = DeliveryStatus.NOT_APPLICABLE
            return True

    def mark_delivered(self) -> bool:
        """Record that the adapter delivered the decision to the agent."""
        with self._lock:
            self._require_delivery_candidate()
            if self.delivery_status is DeliveryStatus.DELIVERED:
                return False
            if self.delivery_status is not DeliveryStatus.PENDING_DELIVERY:
                raise InvalidStateTransition(
                    f"cannot mark delivery from {self.delivery_status.value}"
                )

            self.delivery_status = DeliveryStatus.DELIVERED
            return True

    def mark_delivery_failed(self) -> bool:
        """Record that the adapter could not deliver the decision."""
        with self._lock:
            self._require_delivery_candidate()
            if self.delivery_status is DeliveryStatus.DELIVERY_FAILED:
                return False
            if self.delivery_status is not DeliveryStatus.PENDING_DELIVERY:
                raise InvalidStateTransition(
                    f"cannot mark delivery failure from {self.delivery_status.value}"
                )

            self.delivery_status = DeliveryStatus.DELIVERY_FAILED
            return True

    def _require_delivery_candidate(self) -> None:
        if self.status not in {ApprovalStatus.APPROVED, ApprovalStatus.REJECTED}:
            raise InvalidStateTransition(
                f"delivery requires a decided approval, current status is {self.status.value}"
            )

    def _validate_consistency(self) -> None:
        if self.status is ApprovalStatus.PENDING:
            if (
                self.decision is not None
                or self.resolved_at is not None
                or self.delivery_status is not DeliveryStatus.NOT_APPLICABLE
            ):
                raise InvalidApprovalRequest(
                    "pending approval must not have decision, resolution or delivery state"
                )
            return

        if self.status in {ApprovalStatus.APPROVED, ApprovalStatus.REJECTED}:
            if self.decision is None or self.resolved_at is None or not self.decided_by:
                raise InvalidApprovalRequest(
                    "decided approval requires decision, resolved_at and decided_by"
                )
            if self.delivery_status is DeliveryStatus.NOT_APPLICABLE:
                raise InvalidApprovalRequest("decided approval requires a delivery state")
            return

        if self.decision is not None or self.resolved_at is None:
            raise InvalidApprovalRequest(
                "expired/cancelled approval requires resolved_at and no decision"
            )
        if self.delivery_status is not DeliveryStatus.NOT_APPLICABLE:
            raise InvalidApprovalRequest(
                "expired/cancelled approval must have delivery_status not_applicable"
            )
