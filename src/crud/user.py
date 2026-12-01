from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.crud.base import CRUDBase
from src.models.user import User
from src.schemas.user import UserCreate, UserResponse, UserUpdate


class CRUDUser(CRUDBase[
        User,
        UserCreate,
        UserUpdate,
    ],):

    def __init__(self) -> None:
        super().__init__(User)

    _get_statement = select(User).options(
        selectinload(User.shifts),
    )

    async def get_by_telegram_id_or_none(
        self,
        telegram_id: int,
        session: AsyncSession,
    ) -> User | None:
        """Получить пользователя по телеграм id."""
        result = await session.execute(
            select(User)
            .where(User.telegram_id == telegram_id)
        )
        return result.scalar_one_or_none()

    async def create_user(
        self,
        telegram_id: int,
        username: str,
        hourly_rate: int,
        staff_name: str,
        session: AsyncSession,
    ) -> UserResponse:
        """Создание нового пользователя."""
        user = User(
            telegram_id=telegram_id,
            username=username,
            hourly_rate=hourly_rate,
            staff_name=staff_name
        )
    
        session.add(user)
        await session.commit()
        return UserResponse.model_validate(user)

user_crud = CRUDUser()