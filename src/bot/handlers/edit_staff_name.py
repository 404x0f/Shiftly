from aiogram import F, Router
from aiogram.types import CallbackQuery

from src.bot.api.client import api_client
from src.bot.keyboards.my_profile_menu import get_my_profile_menu

router = Router()


@router.callback_query(F.data == "edit_staff_name")
async def edit_staff_name(callback: CallbackQuery) -> None:
    ...
