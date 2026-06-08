from dataclasses import dataclass
from datetime import datetime
from typing import Literal
from uuid import UUID, uuid4

WakeupStatus = Literal["queued", "picked_up", "completed", "cancelled"]


@dataclass
class WakeupRequest:
    id: UUID
    agent_id: UUID
    reason: str
    status: WakeupStatus
    scheduled_at: datetime | None = None
    picked_up_at: datetime | None = None
    run_id: UUID | None = None

    @staticmethod
    def create(agent_id: UUID, reason: str) -> "WakeupRequest":
        return WakeupRequest(id=uuid4(), agent_id=agent_id, reason=reason, status="queued")
