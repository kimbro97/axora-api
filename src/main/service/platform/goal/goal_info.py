from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from src.main.domain.platform.goal.goal import Goal, GoalStatus


class GoalInfo(BaseModel):
    id: UUID
    company_id: UUID
    project_id: UUID
    title: str
    description: str | None
    status: GoalStatus
    parent_goal_id: UUID | None
    created_at: datetime | None
    updated_at: datetime | None

    @classmethod
    def from_domain(cls, goal: Goal) -> "GoalInfo":
        return cls(
            id=goal.id,
            company_id=goal.company_id,
            project_id=goal.project_id,
            title=goal.title,
            description=goal.description,
            status=goal.status,
            parent_goal_id=goal.parent_goal_id,
            created_at=goal.created_at,
            updated_at=goal.updated_at,
        )
