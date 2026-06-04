from dataclasses import dataclass
from datetime import datetime
from uuid import UUID, uuid4


@dataclass
class Company:
    id: UUID
    name: str
    slug: str
    created_at: datetime | None = None
    updated_at: datetime | None = None

    @staticmethod
    def create(name: str, slug: str) -> "Company":
        return Company(id=uuid4(), name=name, slug=slug)
