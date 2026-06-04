from uuid import UUID

from sqlalchemy import ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import Mapped, mapped_column

from src.main.infras.db.base import Base


class CompanyMembershipModel(Base):
    __tablename__ = "company_memberships"

    user_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True
    )
    company_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("companies.id"), primary_key=True
    )
    role: Mapped[str] = mapped_column(String(50), nullable=False, default="member")
