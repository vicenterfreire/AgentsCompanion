from __future__ import annotations

from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest

from agent_monitor.domain.approvals import Approval, ApprovalStatus, Decision, DeliveryStatus
from agent_monitor.domain.errors import (
    ApprovalExpired,
    ConflictingDecision,
    InvalidApprovalRequest,
    InvalidStateTransition,
)


def test_new_approval_is_pending_with_utc_timestamps(approval_factory, t0):
    approval = approval_factory(created_at=t0, external_id="  external-1  ")

    assert approval.status is ApprovalStatus.PENDING
    assert approval.decision is None
    assert approval.delivery_status is DeliveryStatus.NOT_APPLICABLE
    assert approval.resolved_at is None
    assert approval.external_id == "external-1"
    assert approval.created_at.tzinfo is UTC
    assert approval.expires_at == t0 + timedelta(minutes=5)


def test_decision_is_applied_once(approval_factory, t0):
    approval = approval_factory(created_at=t0)
    at = t0 + timedelta(seconds=30)

    changed = approval.decide(
        Decision.APPROVED,
        at=at,
        decided_by="device-1",
        reason="  reviewed  ",
    )

    assert changed is True
    assert approval.status is ApprovalStatus.APPROVED
    assert approval.decision is Decision.APPROVED
    assert approval.resolved_at == at
    assert approval.decided_by == "device-1"
    assert approval.reason == "reviewed"
    assert approval.delivery_status is DeliveryStatus.PENDING_DELIVERY


def test_same_decision_retry_is_idempotent(approval_factory, t0):
    approval = approval_factory(created_at=t0)
    first_at = t0 + timedelta(seconds=10)

    assert approval.decide(
        Decision.APPROVED, at=first_at, decided_by="device-1"
    ) is True

    resolved_at = approval.resolved_at
    assert approval.decide(
        Decision.APPROVED,
        at=t0 + timedelta(seconds=20),
        decided_by="device-2",
        reason="retry",
    ) is False

    assert approval.status is ApprovalStatus.APPROVED
    assert approval.resolved_at == resolved_at
    assert approval.decided_by == "device-1"
    assert approval.reason is None
    assert approval.delivery_status is DeliveryStatus.PENDING_DELIVERY


def test_conflicting_decision_is_rejected(approval_factory, t0):
    approval = approval_factory(created_at=t0)
    approval.decide(
        Decision.APPROVED,
        at=t0 + timedelta(seconds=10),
        decided_by="device-1",
    )

    with pytest.raises(ConflictingDecision):
        approval.decide(
            Decision.REJECTED,
            at=t0 + timedelta(seconds=20),
            decided_by="device-1",
        )

    assert approval.status is ApprovalStatus.APPROVED
    assert approval.decision is Decision.APPROVED


def test_decision_at_deadline_expires_and_never_approves(approval_factory, t0):
    approval = approval_factory(created_at=t0)
    deadline = approval.expires_at

    with pytest.raises(ApprovalExpired):
        approval.decide(
            Decision.APPROVED,
            at=deadline,
            decided_by="device-1",
        )

    assert approval.status is ApprovalStatus.EXPIRED
    assert approval.decision is None
    assert approval.resolved_at == deadline
    assert approval.delivery_status is DeliveryStatus.NOT_APPLICABLE


def test_expired_approval_cannot_be_decided(approval_factory, t0):
    approval = approval_factory(created_at=t0)
    approval.expire(at=approval.expires_at)

    with pytest.raises(ApprovalExpired):
        approval.decide(
            Decision.APPROVED,
            at=t0 + timedelta(minutes=6),
            decided_by="device-1",
        )

    assert approval.status is ApprovalStatus.EXPIRED
    assert approval.decision is None


def test_expire_is_idempotent(approval_factory, t0):
    approval = approval_factory(created_at=t0)

    assert approval.expire(at=approval.expires_at) is True
    assert approval.expire(at=approval.expires_at + timedelta(seconds=10)) is False
    assert approval.status is ApprovalStatus.EXPIRED


def test_expire_before_deadline_is_rejected(approval_factory, t0):
    approval = approval_factory(created_at=t0)

    with pytest.raises(InvalidStateTransition):
        approval.expire(at=t0 + timedelta(minutes=4))

    assert approval.status is ApprovalStatus.PENDING


def test_cancel_prevents_decision(approval_factory, t0):
    approval = approval_factory(created_at=t0)
    at = t0 + timedelta(seconds=10)

    assert approval.cancel(at=at, reason="  adapter disconnected  ") is True
    assert approval.status is ApprovalStatus.CANCELLED
    assert approval.resolved_at == at
    assert approval.reason == "adapter disconnected"
    assert approval.delivery_status is DeliveryStatus.NOT_APPLICABLE

    with pytest.raises(InvalidStateTransition):
        approval.decide(Decision.APPROVED, at=at, decided_by="device-1")


def test_cancel_is_idempotent(approval_factory, t0):
    approval = approval_factory(created_at=t0)
    approval.cancel(at=t0 + timedelta(seconds=10))

    assert approval.cancel(at=t0 + timedelta(seconds=20)) is False
    assert approval.status is ApprovalStatus.CANCELLED


def test_cancel_after_deadline_expires_instead_of_cancelling(approval_factory, t0):
    approval = approval_factory(created_at=t0)

    with pytest.raises(ApprovalExpired):
        approval.cancel(at=approval.expires_at, reason="too late")

    assert approval.status is ApprovalStatus.EXPIRED
    assert approval.decision is None
    assert approval.delivery_status is DeliveryStatus.NOT_APPLICABLE


def test_delivery_lifecycle_is_separate_from_decision(approval_factory, t0):
    approval = approval_factory(created_at=t0)
    approval.decide(
        Decision.REJECTED,
        at=t0 + timedelta(seconds=10),
        decided_by="device-1",
    )

    assert approval.delivery_status is DeliveryStatus.PENDING_DELIVERY
    assert approval.mark_delivered() is True
    assert approval.delivery_status is DeliveryStatus.DELIVERED
    assert approval.mark_delivered() is False

    with pytest.raises(InvalidStateTransition):
        approval.mark_delivery_failed()


def test_delivery_failure_is_recorded_without_changing_decision(approval_factory, t0):
    approval = approval_factory(created_at=t0)
    approval.decide(
        Decision.APPROVED,
        at=t0 + timedelta(seconds=10),
        decided_by="device-1",
    )

    assert approval.mark_delivery_failed() is True
    assert approval.delivery_status is DeliveryStatus.DELIVERY_FAILED
    assert approval.status is ApprovalStatus.APPROVED
    assert approval.decision is Decision.APPROVED
    assert approval.mark_delivery_failed() is False


def test_delivery_requires_a_decision(approval_factory, t0):
    approval = approval_factory(created_at=t0)

    with pytest.raises(InvalidStateTransition):
        approval.mark_delivered()


def test_naive_datetime_is_rejected(approval_factory):
    naive = datetime(2026, 1, 1, 12, 0)

    with pytest.raises(ValueError):
        approval_factory(created_at=naive)


def test_approval_requires_tool_name_and_summary(approval_factory, t0):
    with pytest.raises(InvalidApprovalRequest):
        approval_factory(created_at=t0, tool_name="   ")

    with pytest.raises(InvalidApprovalRequest):
        approval_factory(created_at=t0, summary="   ")


def test_expiry_must_be_after_creation(approval_factory, t0):
    with pytest.raises(InvalidApprovalRequest):
        approval_factory(created_at=t0, expires_at=t0)


def test_pending_approval_cannot_be_constructed_with_decision(t0):
    with pytest.raises(InvalidApprovalRequest):
        Approval(
            session_id=uuid4(),
            agent_id=uuid4(),
            tool_name="Bash",
            summary="Run tests",
            created_at=t0,
            expires_at=t0 + timedelta(minutes=1),
            decision=Decision.APPROVED,
        )
