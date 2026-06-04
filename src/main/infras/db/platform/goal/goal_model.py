from uuid import UUID, uuid4

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import Mapped, mapped_column

from src.main.domain.platform.goal.goal import Goal
from src.main.infras.db.base import Base, TimestampMixin


class GoalModel(Base, TimestampMixin):
    __tablename__ = "goals"

    id: Mapped[UUID] = mapped_column(PG_UUID(as_uuid=True), primary_key=True, default=uuid4)
    company_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("companies.id"), nullable=False
    )
    project_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("projects.id"), nullable=False
    )
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(50), nullable=False, default="open")
    parent_goal_id: Mapped[UUID | None] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("goals.id"), nullable=True
    )

    def to_domain(self) -> Goal:
        return Goal(
            id=self.id,
            company_id=self.company_id,
            project_id=self.project_id,
            title=self.title,
            description=self.description,
            status=self.status,
            parent_goal_id=self.parent_goal_id,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )
