from aiogram import F, Router
from aiogram.types import CallbackQuery

router = Router()


@router.callback_query(F.data == "my_shifts")
async def my_shifts(callback: CallbackQuery):
    await callback.answer()

    await callback.message.answer(
        "Здесь будут твои смены."
    )


@router.callback_query(F.data == "settings")
async def settings(callback: CallbackQuery):
    await callback.answer()

    await callback.message.answer(
        "Настройки."
    )