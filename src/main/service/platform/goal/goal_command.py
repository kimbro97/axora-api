from dataclasses import dataclass
from uuid import UUID


@dataclass
class CreateGoalCommand:
    company_id: UUID
    project_id: UUID
    title: str
    description: str | None = None
    parent_goal_id: UUID | None = None
