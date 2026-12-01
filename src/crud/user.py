from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.models.user import User
from src.schemas.user import UserResponse, UserUpdate


class CRUDUser:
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

    async def edit_user(
        self,
        telegram_id: int,
        user_data: UserUpdate,
        session: AsyncSession,
    ) -> UserResponse | None:
        user = await self.get_by_telegram_id_or_none(
            telegram_id=telegram_id,
            session=session,
        )

        if user is None:
            return None

        update_data = user_data.model_dump(exclude_unset=True)

        for field, value in update_data.items():
            setattr(user, field, value)

        await session.commit()

        return UserResponse.model_validate(user)

user_crud = CRUDUser()