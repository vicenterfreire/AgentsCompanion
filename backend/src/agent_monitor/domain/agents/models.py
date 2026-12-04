"""Agent entities and capability declarations."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from uuid import UUID, uuid4

from agent_monitor.domain.utc import require_utc


class AgentKind(str, Enum):
    """Known agent products and the simulated adapter."""

    CLAUDE_CODE = "claude_code"
    CODEX = "codex"
    GEMINI_CLI = "gemini_cli"
    CURSOR = "cursor"
    GITHUB_COPILOT = "github_copilot"
    SIMULATED = "simulated"


@dataclass(frozen=True, slots=True)
class AgentCapabilities:
    """Capabilities declared independently by each adapter."""

    lifecycle_events: bool = False
    approval_interception: bool = False
    approval_response: bool = False
    session_identity: bool = False
    recovery: bool = False


@dataclass(slots=True)
class Agent:
    """A registered agent product or simulated adapter instance."""

    name: str
    kind: AgentKind
    created_at: datetime
    capabilities: AgentCapabilities = field(default_factory=AgentCapabilities)
    id: UUID = field(default_factory=uuid4)

    def __post_init__(self) -> None:
        self.name = self.name.strip()
        if not self.name:
            raise ValueError("agent name must not be empty")

        self.kind = AgentKind(self.kind)
        self.created_at = require_utc(self.created_at)
