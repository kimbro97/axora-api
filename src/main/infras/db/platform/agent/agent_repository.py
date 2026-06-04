from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.main.domain.platform.agent.agent import Agent
from src.main.infras.db.platform.agent.agent_model import AgentModel


class SqlAlchemyAgentRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def find_by_id(self, id: UUID) -> Agent | None:
        row = await self._session.get(AgentModel, id)
        return row.to_domain() if row else None

    async def find_by_company_id(self, company_id: UUID) -> list[Agent]:
        result = await self._session.execute(
            select(AgentModel).where(AgentModel.company_id == company_id)
        )
        return [row.to_domain() for row in result.scalars().all()]

    async def save(self, agent: Agent) -> Agent:
        row = await self._session.get(AgentModel, agent.id)
        if row is None:
            row = AgentModel(
                id=agent.id,
                company_id=agent.company_id,
                name=agent.name,
                role=agent.role,
                title=agent.title,
                reports_to=agent.reports_to,
                adapter_type=agent.adapter_type,
                adapter_config=agent.adapter_config,
                status=agent.status,
                budget_monthly_cents=agent.budget_monthly_cents,
                spent_monthly_cents=agent.spent_monthly_cents,
                paused_at=agent.paused_at,
                pause_reason=agent.pause_reason,
            )
            self._session.add(row)
        else:
            row.name = agent.name
            row.role = agent.role
            row.title = agent.title
            row.reports_to = agent.reports_to
            row.adapter_type = agent.adapter_type
            row.adapter_config = agent.adapter_config
            row.status = agent.status
            row.budget_monthly_cents = agent.budget_monthly_cents
            row.spent_monthly_cents = agent.spent_monthly_cents
            row.paused_at = agent.paused_at
            row.pause_reason = agent.pause_reason
        await self._session.flush()
        return row.to_domain()
