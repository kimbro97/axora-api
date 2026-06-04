from dataclasses import dataclass
from datetime import datetime
from typing import Literal
from uuid import UUID

AuthorType = Literal["user", "agent", "system"]


@dataclass
class IssueComment:
    id: UUID
    issue_id: UUID
    author_type: AuthorType
    body: str
    author_id: UUID | None = None
    created_at: datetime | None = None
