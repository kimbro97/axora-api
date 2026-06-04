from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID as PG_UUID
from sqlalchemy.orm import Mapped, mapped_column

from src.main.domain.platform.issue.issue import Issue
from src.main.infras.db.base import Base, TimestampMixin


class IssueModel(Base, TimestampMixin):
    __tablename__ = "issues"

    id: Mapped[UUID] = mapped_column(PG_UUID(as_uuid=True), primary_key=True, default=uuid4)
    company_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("companies.id"), nullable=False
    )
    project_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False
    )
    goal_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("goals.id"), nullable=False
    )
    parent_id: Mapped[UUID | None] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("issues.id"), nullable=True
    )
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(50), nullable=False, default="backlog")
    priority: Mapped[str] = mapped_column(String(50), nullable=False, default="medium")
    work_mode: Mapped[str] = mapped_column(String(100), nullable=False, default="auto")
    assignee_agent_id: Mapped[UUID | None] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("agents.id"), nullable=True
    )
    checkout_run_id: Mapped[UUID | None] = mapped_column(PG_UUID(as_uuid=True), nullable=True)
    execution_run_id: Mapped[UUID | None] = mapped_column(PG_UUID(as_uuid=True), nullable=True)
    execution_locked_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    execution_state: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    created_by_agent_id: Mapped[UUID | None] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("agents.id"), nullable=True
    )
    created_by_user_id: Mapped[UUID | None] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("users.id"), nullable=True
    )

    def to_domain(self) -> Issue:
        return Issue(
            id=self.id,
            company_id=self.company_id,
            project_id=self.project_id,
            goal_id=self.goal_id,
            parent_id=self.parent_id,
            title=self.title,
            description=self.description,
            status=self.status,
            priority=self.priority,
            work_mode=self.work_mode,
            assignee_agent_id=self.assignee_agent_id,
            checkout_run_id=self.checkout_run_id,
            execution_run_id=self.execution_run_id,
            execution_locked_at=self.execution_locked_at,
            execution_state=self.execution_state or {},
            created_by_agent_id=self.created_by_agent_id,
            created_by_user_id=self.created_by_user_id,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )
