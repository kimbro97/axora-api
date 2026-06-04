from typing import Protocol
from uuid import UUID

from src.main.domain.platform.user.user import User


class UserRepository(Protocol):
    async def find_by_id(self, id: UUID) -> User | None: ...
    async def find_by_email(self, email: str) -> User | None: ...
    async def save(self, user: User) -> User: ...
