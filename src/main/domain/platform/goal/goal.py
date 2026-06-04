from dataclasses import dataclass
from datetime import datetime
from typing import Literal
from uuid import UUID, uuid4

GoalStatus = Literal["open", "in_progress", "done", "cancelled"]


@dataclass
class Goal:
    id: UUID
    company_id: UUID
    project_id: UUID
    title: str
    status: GoalStatus
    description: str | None = None
    parent_goal_id: UUID | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    @staticmethod
    def create(
        company_id: UUID,
        project_id: UUID,
        title: str,
        description: str | None = None,
        parent_goal_id: UUID | None = None,
    ) -> "Goal":
        return Goal(
            id=uuid4(),
            company_id=company_id,
            project_id=project_id,
            title=title,
            description=description,
            status="open",
            parent_goal_id=parent_goal_id,
        )
