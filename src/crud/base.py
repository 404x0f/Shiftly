from typing import Generic, Type, TypeVar

from sqlalchemy.ext.asyncio import AsyncSession

ModelType = TypeVar('ModelType')

CreateSchemaType = TypeVar('CreateSchemaType')

UpdateSchemaType = TypeVar('UpdateSchemaType')


class CRUDBase(
    Generic[
        ModelType,
        CreateSchemaType,
        UpdateSchemaType,
    ],
):
    """Базовый CRUD-класс для работы с SQLAlchemy моделями.

    Generic позволяет указать типы один раз при наследовании:

    Пример:
    ```
        class CRUDUser(
            CRUDBase[
                User,
                UserCreate,
                UserUpdate,
            ]
        ):
            pass

        user_crud = CRUDUser(User)
    ```

    Где:
        * `ModelType` — SQLAlchemy модель
        * `CreateSchemaType` — схема создания
        * `UpdateSchemaType` — схема обновления
    """

    def __init__(self, model: Type[ModelType]) -> None:
        """Инициализирует CRUD-объект."""
        self.model = model

    async def update(
        self,
        db_obj: ModelType,
        obj_in: UpdateSchemaType,
        session: AsyncSession,
    ) -> ModelType:
        """Обновляет существующий объект."""
        update_data = obj_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            #  Лишние поля отсекаются extra_forbiden в схемах pydantic
            setattr(db_obj, field, value)

        session.add(db_obj)
        await session.flush()

        return db_obj