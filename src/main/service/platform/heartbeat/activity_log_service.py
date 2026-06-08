from uuid import UUID

from src.main.domain.platform.heartbeat.activity_log import ActivityLog, ActorType
from src.main.domain.platform.heartbeat.activity_log_repository import ActivityLogRepository


class ActivityLogService:
    def __init__(self, activity_log_repository: ActivityLogRepository) -> None:
        self.activity_log_repository = activity_log_repository

    async def record(
        self,
        actor_type: ActorType,
        action: str,
        actor_id: UUID | None = None,
        target_type: str | None = None,
        target_id: UUID | None = None,
        payload: dict | None = None,
    ) -> None:
        await self.activity_log_repository.save(
            ActivityLog.record(
                actor_type=actor_type,
                action=action,
                actor_id=actor_id,
                target_type=target_type,
                target_id=target_id,
                payload=payload or {},
            )
        )
