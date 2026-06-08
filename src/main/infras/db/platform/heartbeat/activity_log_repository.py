from sqlalchemy.ext.asyncio import AsyncSession

from src.main.domain.platform.heartbeat.activity_log import ActivityLog
from src.main.infras.db.platform.heartbeat.activity_log_model import ActivityLogModel


class SqlAlchemyActivityLogRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def save(self, log: ActivityLog) -> ActivityLog:
        row = ActivityLogModel(
            id=log.id,
            actor_type=log.actor_type,
            actor_id=log.actor_id,
            action=log.action,
            target_type=log.target_type,
            target_id=log.target_id,
            payload=log.payload,
        )
        self._session.add(row)
        await self._session.flush()
        return row.to_domain()
