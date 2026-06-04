from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal
from uuid import UUID, uuid4

IssueStatus = Literal["backlog", "todo", "in_progress", "in_review", "done", "cancelled"]
IssuePriority = Literal["low", "medium", "high", "critical"]

_VALID_TRANSITIONS: dict[str, list[str]] = {
    "backlog":     ["todo", "cancelled"],
    "todo":        ["in_progress", "cancelled"],
    "in_progress": ["done", "in_review", "cancelled"],
    "in_review":   ["todo", "cancelled"],
    "done":        [],
    "cancelled":   [],
}


@dataclass
class Issue:
    id: UUID
    company_id: UUID
    project_id: UUID
    goal_id: UUID  # I-4: 누락 금지
    title: str
    status: IssueStatus
    priority: IssuePriority
    work_mode: str
    description: str | None = None
    parent_id: UUID | None = None
    assignee_agent_id: UUID | None = None
    checkout_run_id: UUID | None = None
    execution_run_id: UUID | None = None
    execution_locked_at: datetime | None = None
    execution_state: dict = field(default_factory=dict)
    created_by_agent_id: UUID | None = None
    created_by_user_id: UUID | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    @staticmethod
    def create(
        company_id: UUID,
        project_id: UUID,
        goal_id: UUID,
        title: str,
        priority: IssuePriority = "medium",
        work_mode: str = "auto",
        description: str | None = None,
        assignee_agent_id: UUID | None = None,
        parent_id: UUID | None = None,
        created_by_user_id: UUID | None = None,
    ) -> "Issue":
        return Issue(
            id=uuid4(),
            company_id=company_id,
            project_id=project_id,
            goal_id=goal_id,
            title=title,
            description=description,
            status="backlog",
            priority=priority,
            work_mode=work_mode,
            assignee_agent_id=assignee_agent_id,
            parent_id=parent_id,
            created_by_user_id=created_by_user_id,
        )

    def can_checkout_by(self, agent_id: UUID) -> bool:
        if self.status not in ("backlog", "todo"):
            return False
        if self.checkout_run_id is not None:
            return False
        if self.assignee_agent_id is not None and self.assignee_agent_id != agent_id:
            return False
        return True

    def transition_to(self, new_status: IssueStatus) -> None:
        allowed = _VALID_TRANSITIONS.get(self.status, [])
        if new_status not in allowed:
            raise ValueError(f"Cannot transition issue from '{self.status}' to '{new_status}'")
        self.status = new_status
