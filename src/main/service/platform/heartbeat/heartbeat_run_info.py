from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from src.main.domain.platform.heartbeat.heartbeat_run import HeartbeatRun, RunStatus


class HeartbeatRunInfo(BaseModel):
    id: UUID
    agent_id: UUID
    status: RunStatus
    issue_id: UUID | None
    output: str | None
    total_cost_cents: int
    error: str | None
    started_at: datetime | None
    completed_at: datetime | None

    @classmethod
    def from_domain(cls, run: HeartbeatRun) -> "HeartbeatRunInfo":
        return cls(
            id=run.id,
            agent_id=run.agent_id,
            status=run.status,
            issue_id=run.issue_id,
            output=run.output,
            total_cost_cents=run.total_cost_cents,
            error=run.error,
            started_at=run.started_at,
            completed_at=run.completed_at,
        )
