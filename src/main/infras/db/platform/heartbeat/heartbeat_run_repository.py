from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.main.domain.platform.heartbeat.heartbeat_run import HeartbeatRun
from src.main.infras.db.platform.heartbeat.heartbeat_run_model import HeartbeatRunModel


class SqlAlchemyHeartbeatRunRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def save(self, run: HeartbeatRun) -> HeartbeatRun:
        row = await self._session.get(HeartbeatRunModel, run.id)
        if row is None:
            row = HeartbeatRunModel(
                id=run.id,
                agent_id=run.agent_id,
                issue_id=run.issue_id,
                status=run.status,
                output=run.output,
                total_cost_cents=run.total_cost_cents,
                error=run.error,
                completed_at=run.completed_at,
            )
            self._session.add(row)
        else:
            row.status = run.status
            row.issue_id = run.issue_id
            row.output = run.output
            row.total_cost_cents = run.total_cost_cents
            row.error = run.error
            row.completed_at = run.completed_at
        await self._session.flush()
        return row.to_domain()

    async def find_by_id(self, run_id: UUID) -> HeartbeatRun | None:
        row = await self._session.get(HeartbeatRunModel, run_id)
        return row.to_domain() if row else None

    async def find_by_agent_id(self, agent_id: UUID, limit: int = 20) -> list[HeartbeatRun]:
        stmt = (
            select(HeartbeatRunModel)
            .where(HeartbeatRunModel.agent_id == agent_id)
            .order_by(HeartbeatRunModel.started_at.desc())
            .limit(limit)
        )
        result = await self._session.execute(stmt)
        return [row.to_domain() for row in result.scalars().all()]
