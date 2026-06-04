from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.main.domain.platform.user.user import User
from src.main.infras.db.platform.user.user_model import UserModel


class SqlAlchemyUserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def find_by_id(self, id: UUID) -> User | None:
        row = await self._session.get(UserModel, id)
        return row.to_domain() if row else None

    async def find_by_email(self, email: str) -> User | None:
        result = await self._session.execute(
            select(UserModel).where(UserModel.email == email)
        )
        row = result.scalar_one_or_none()
        return row.to_domain() if row else None

    async def save(self, user: User) -> User:
        row = await self._session.get(UserModel, user.id)
        if row is None:
            row = UserModel(
                id=user.id,
                email=user.email,
                password_hash=user.password_hash,
                display_name=user.display_name,
            )
            self._session.add(row)
        else:
            row.email = user.email
            row.password_hash = user.password_hash
            row.display_name = user.display_name
        await self._session.flush()
        return row.to_domain()
