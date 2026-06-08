from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Literal
from uuid import UUID, uuid4

RunStatus = Literal["pending", "running", "completed", "failed", "rejected", "cancelled"]


@dataclass
class HeartbeatRun:
    id: UUID
    agent_id: UUID
    status: RunStatus
    issue_id: UUID | None = None
    output: str | None = None
    total_cost_cents: int = 0
    error: str | None = None
    started_at: datetime | None = None
    completed_at: datetime | None = None

    @staticmethod
    def create(agent_id: UUID) -> "HeartbeatRun":
        return HeartbeatRun(id=uuid4(), agent_id=agent_id, status="pending")

    def start(self, issue_id: UUID) -> None:
        self.status = "running"
        self.issue_id = issue_id

    def complete(self, output: str, cost_cents: int = 0) -> None:
        self.status = "completed"
        self.output = output
        self.total_cost_cents = cost_cents
        self.completed_at = datetime.now(UTC)

    def reject(self, reason: str) -> None:
        self.status = "rejected"
        self.error = reason
        self.completed_at = datetime.now(UTC)

    def fail(self, error: str) -> None:
        self.status = "failed"
        self.error = error
        self.completed_at = datetime.now(UTC)
