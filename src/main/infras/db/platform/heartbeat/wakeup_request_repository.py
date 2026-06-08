from sqlalchemy.ext.asyncio import AsyncSession

from src.main.domain.platform.heartbeat.wakeup_request import WakeupRequest
from src.main.infras.db.platform.heartbeat.wakeup_request_model import WakeupRequestModel


class SqlAlchemyWakeupRequestRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def save(self, request: WakeupRequest) -> WakeupRequest:
        row = WakeupRequestModel(
            id=request.id,
            agent_id=request.agent_id,
            reason=request.reason,
            status=request.status,
        )
        self._session.add(row)
        await self._session.flush()
        return row.to_domain()
