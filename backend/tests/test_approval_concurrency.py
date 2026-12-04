from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from threading import Barrier

from agent_monitor.domain.approvals import ApprovalStatus, Decision
from agent_monitor.domain.errors import ConflictingDecision


def test_conflicting_concurrent_decisions_have_one_winner(approval_factory, t0):
    approval = approval_factory(created_at=t0)
    workers = 8
    barrier = Barrier(workers)
    decisions = [Decision.APPROVED, Decision.REJECTED] * (workers // 2)

    def attempt(decision: Decision) -> tuple[str, bool | None]:
        barrier.wait()
        try:
            changed = approval.decide(
                decision,
                at=t0 + timedelta(seconds=10),
                decided_by="device-1",
            )
            return ("decided", changed)
        except ConflictingDecision:
            return ("conflict", None)

    with ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(executor.map(attempt, decisions))

    winners = [result for result in results if result == ("decided", True)]
    conflicts = [result for result in results if result[0] == "conflict"]

    assert len(winners) == 1
    assert len(conflicts) == workers // 2
    assert approval.status in {ApprovalStatus.APPROVED, ApprovalStatus.REJECTED}
    assert approval.decision is not None
    assert approval.delivery_status.value == "pending_delivery"


def test_concurrent_same_decisions_are_idempotent(approval_factory, t0):
    approval = approval_factory(created_at=t0)
    workers = 8
    barrier = Barrier(workers)

    def attempt(_: int) -> bool:
        barrier.wait()
        return approval.decide(
            Decision.APPROVED,
            at=t0 + timedelta(seconds=10),
            decided_by="device-1",
        )

    with ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(executor.map(attempt, range(workers)))

    assert results.count(True) == 1
    assert results.count(False) == workers - 1
    assert approval.status is ApprovalStatus.APPROVED
    assert approval.decision is Decision.APPROVED
