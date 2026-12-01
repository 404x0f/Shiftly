from aiogram import F, Router
from aiogram.types import CallbackQuery

from src.bot.keyboards.main_menu import get_main_menu

router = Router()


@router.callback_query(F.data == "back_to_menu")
async def back_to_menu(callback: CallbackQuery) -> None:
    await callback.message.edit_text(
        text=(
            "👋 Добро пожаловать в Shiftly!\n"
            "📋 Выберите нужный раздел:"
        ),
        reply_markup=get_main_menu(),
    )

    await callback.answer()