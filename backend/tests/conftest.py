from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Callable
from uuid import UUID, uuid4

import pytest

from agent_monitor.domain.approvals import Approval


@pytest.fixture
def t0() -> datetime:
    return datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


@pytest.fixture
def approval_factory() -> Callable[..., Approval]:
    def factory(
        *,
        created_at: datetime,
        expires_at: datetime | None = None,
        session_id: UUID | None = None,
        agent_id: UUID | None = None,
        tool_name: str = "Bash",
        summary: str = "Run unit tests",
        external_id: str | None = None,
    ) -> Approval:
        return Approval.create(
            session_id=session_id or uuid4(),
            agent_id=agent_id or uuid4(),
            tool_name=tool_name,
            summary=summary,
            created_at=created_at,
            expires_at=expires_at or created_at + timedelta(minutes=5),
            external_id=external_id,
        )

    return factory
