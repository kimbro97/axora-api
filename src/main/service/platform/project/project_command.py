from dataclasses import dataclass
from uuid import UUID


@dataclass
class CreateProjectCommand:
    company_id: UUID
    name: str
    slug: str
