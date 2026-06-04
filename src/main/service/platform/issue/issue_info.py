from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from src.main.domain.platform.issue.issue import Issue, IssuePriority, IssueStatus


class IssueInfo(BaseModel):
    id: UUID
    company_id: UUID
    project_id: UUID
    goal_id: UUID
    parent_id: UUID | None
    title: str
    description: str | None
    status: IssueStatus
    priority: IssuePriority
    work_mode: str
    assignee_agent_id: UUID | None
    created_by_user_id: UUID | None
    created_at: datetime | None
    updated_at: datetime | None

    @classmethod
    def from_domain(cls, issue: Issue) -> "IssueInfo":
        return cls(
            id=issue.id,
            company_id=issue.company_id,
            project_id=issue.project_id,
            goal_id=issue.goal_id,
            parent_id=issue.parent_id,
            title=issue.title,
            description=issue.description,
            status=issue.status,
            priority=issue.priority,
            work_mode=issue.work_mode,
            assignee_agent_id=issue.assignee_agent_id,
            created_by_user_id=issue.created_by_user_id,
            created_at=issue.created_at,
            updated_at=issue.updated_at,
        )
