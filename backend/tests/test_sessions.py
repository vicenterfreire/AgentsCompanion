from __future__ import annotations

from datetime import timedelta
from uuid import uuid4

import pytest

from agent_monitor.domain.errors import InvalidStateTransition
from agent_monitor.domain.sessions import Session, SessionStatus


def test_session_follows_valid_transitions(t0):
    session = Session(agent_id=uuid4(), created_at=t0)
    approval_id = uuid4()

    assert session.status is SessionStatus.STARTING
    assert session.transition_to(SessionStatus.RUNNING, at=t0 + timedelta(seconds=1)) is True

    session.wait_for_approval(approval_id, at=t0 + timedelta(seconds=2))
    assert session.status is SessionStatus.WAITING_APPROVAL
    assert session.current_approval_id == approval_id

    session.resume(at=t0 + timedelta(seconds=3))
    assert session.status is SessionStatus.RUNNING
    assert session.current_approval_id is None

    assert session.transition_to(SessionStatus.COMPLETED, at=t0 + timedelta(seconds=4)) is True
    assert session.status is SessionStatus.COMPLETED


def test_completed_session_is_terminal(t0):
    session = Session(agent_id=uuid4(), created_at=t0)
    session.transition_to(SessionStatus.RUNNING, at=t0 + timedelta(seconds=1))
    session.transition_to(SessionStatus.COMPLETED, at=t0 + timedelta(seconds=2))

    with pytest.raises(InvalidStateTransition):
        session.transition_to(SessionStatus.RUNNING, at=t0 + timedelta(seconds=3))


def test_unknown_session_can_recover(t0):
    session = Session(agent_id=uuid4(), created_at=t0)
    session.transition_to(SessionStatus.RUNNING, at=t0 + timedelta(seconds=1))
    session.transition_to(SessionStatus.UNKNOWN, at=t0 + timedelta(seconds=2))
    session.transition_to(SessionStatus.RUNNING, at=t0 + timedelta(seconds=3))

    assert session.status is SessionStatus.RUNNING


def test_session_activity_does_not_change_status(t0):
    session = Session(agent_id=uuid4(), created_at=t0)
    session.transition_to(SessionStatus.RUNNING, at=t0 + timedelta(seconds=1))
    session.mark_activity(at=t0 + timedelta(seconds=2))

    assert session.status is SessionStatus.RUNNING
    assert session.last_activity_at == t0 + timedelta(seconds=2)
    assert session.updated_at == t0 + timedelta(seconds=2)


def test_session_cannot_resume_when_not_waiting(t0):
    session = Session(agent_id=uuid4(), created_at=t0)

    with pytest.raises(InvalidStateTransition):
        session.resume(at=t0 + timedelta(seconds=1))
