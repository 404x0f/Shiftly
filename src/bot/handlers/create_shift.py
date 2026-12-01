from aiogram import F, Router
from aiogram.types import CallbackQuery

from src.bot.keyboards.add_shift_menu import get_create_shift_menu

router = Router()


@router.callback_query(F.data == "create_shift")
async def create_shift(callback: CallbackQuery):
    await callback.message.edit_text(
        text=(
            "➕ Добавление новой смены\n\n"
            "Выберите удобный способ добавления:\n\n"
            "🤖 С помощью ИИ — отправьте скриншот или файл "
            "с рабочим графиком. ИИ распознает смены автоматически.\n\n"
            "📅 Вручную — выберите дату и время с помощью кнопок.\n\n"
            "✍️ По шаблону — отправьте дату и время "
            "в установленном формате."
        ),
        reply_markup=get_create_shift_menu(),
    )