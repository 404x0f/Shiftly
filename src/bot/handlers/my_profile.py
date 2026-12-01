from aiogram import F, Router
from aiogram.types import CallbackQuery

from src.bot.all_texts import BotTexts
from src.bot.api.client import api_client
from src.bot.keyboards.my_profile_menu import get_my_profile_menu

router = Router()


@router.callback_query(F.data == "my_profile")
async def my_profile(callback: CallbackQuery) -> None:
    telegram_id = callback.from_user.id

    user = await api_client.get_user(telegram_id)

    await callback.message.edit_text(
        text=BotTexts.profile_info(
            staff_name=user["staff_name"],
            hourly_rate=user["hourly_rate"],
        ),
        reply_markup=get_my_profile_menu(),
    )
