from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from src.bot.keyboards.common import add_back_to_menu_button


def get_my_profile_menu() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    builder.button(
        text="✏️ Изменить имя в графике",
        callback_data="edit_staff_name",
    )
    builder.button(
        text="💰 Изменить часовую ставку",
        callback_data="edit_hourly_rate",
    )

    add_back_to_menu_button(builder)

    builder.adjust(1)

    return builder.as_markup()