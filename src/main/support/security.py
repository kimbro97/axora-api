from fastapi import Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.main.domain.platform.user.user import User
from src.main.infras.db.database import get_db
from src.main.infras.db.platform.user.user_model import UserModel
from src.main.support.config import settings


async def current_user(session: AsyncSession = Depends(get_db)) -> User:
    if settings.ENVIRONMENT == "development":
        result = await session.execute(
            select(UserModel).where(UserModel.email == "dev@axora.local")
        )
        row = result.scalar_one_or_none()
        if row:
            return row.to_domain()
    raise HTTPException(status_code=401, detail="인증이 필요합니다.")
