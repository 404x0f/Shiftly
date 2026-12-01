from aiogram import F, Router
from aiogram.types import CallbackQuery

from src.bot.api.client import api_client
from src.bot.keyboards.my_profile_menu import get_my_profile_menu

router = Router()


@router.callback_query(F.data == "my_profile")
async def my_profile(callback: CallbackQuery) -> None:
    telegram_id = callback.from_user.id

    user = await api_client.get_user(telegram_id)

    await callback.message.edit_text(
        text=(
            "👤 Информация профиля:\n\n"
            f"📝 Имя в графике: {user['staff_name']}\n"
            f"💰 Часовая ставка: {user['hourly_rate']} ₽/час"
        ),
        reply_markup=get_my_profile_menu(),
    )
