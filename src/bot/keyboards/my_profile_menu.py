from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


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
    builder.button(
        text="⬅️ Назад",
        callback_data="back_to_menu",
    )

    builder.adjust(1)

    return builder.as_markup()