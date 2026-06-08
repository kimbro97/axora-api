from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal
from uuid import UUID, uuid4

ActorType = Literal["user", "agent", "system"]


@dataclass
class ActivityLog:
    id: UUID
    actor_type: ActorType
    action: str
    actor_id: UUID | None = None
    target_type: str | None = None
    target_id: UUID | None = None
    payload: dict = field(default_factory=dict)
    occurred_at: datetime | None = None

    @staticmethod
    def record(
        actor_type: ActorType,
        action: str,
        actor_id: UUID | None = None,
        target_type: str | None = None,
        target_id: UUID | None = None,
        payload: dict | None = None,
    ) -> "ActivityLog":
        return ActivityLog(
            id=uuid4(),
            actor_type=actor_type,
            action=action,
            actor_id=actor_id,
            target_type=target_type,
            target_id=target_id,
            payload=payload or {},
        )
