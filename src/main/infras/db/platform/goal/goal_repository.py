from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.main.domain.platform.goal.goal import Goal, GoalStatus
from src.main.infras.db.platform.goal.goal_model import GoalModel


class SqlAlchemyGoalRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def find_by_id(self, id: UUID) -> Goal | None:
        row = await self._session.get(GoalModel, id)
        return row.to_domain() if row else None

    async def find_by_company_id(
        self,
        company_id: UUID,
        status: GoalStatus | None = None,
    ) -> list[Goal]:
        stmt = select(GoalModel).where(GoalModel.company_id == company_id)
        if status is not None:
            stmt = stmt.where(GoalModel.status == status)
        result = await self._session.execute(stmt)
        return [row.to_domain() for row in result.scalars().all()]

    async def save(self, goal: Goal) -> Goal:
        row = await self._session.get(GoalModel, goal.id)
        if row is None:
            row = GoalModel(
                id=goal.id,
                company_id=goal.company_id,
                project_id=goal.project_id,
                title=goal.title,
                description=goal.description,
                status=goal.status,
                parent_goal_id=goal.parent_goal_id,
            )
            self._session.add(row)
        else:
            row.title = goal.title
            row.description = goal.description
            row.status = goal.status
            row.parent_goal_id = goal.parent_goal_id
        await self._session.flush()
        return row.to_domain()
