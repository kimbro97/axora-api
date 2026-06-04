from dataclasses import dataclass
from uuid import UUID

from src.main.domain.platform.issue.issue import IssuePriority, IssueStatus


@dataclass
class CreateIssueCommand:
    company_id: UUID
    project_id: UUID
    goal_id: UUID
    title: str
    description: str | None = None
    priority: IssuePriority = "medium"
    assignee_agent_id: UUID | None = None
    parent_id: UUID | None = None
    created_by_user_id: UUID | None = None
    work_mode: str = "auto"


@dataclass
class UpdateIssueCommand:
    company_id: UUID
    issue_id: UUID
    title: str | None = None
    description: str | None = None
    status: IssueStatus | None = None
    priority: IssuePriority | None = None
    assignee_agent_id: UUID | None = None
