from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def get_main_menu() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    builder.button(
        text="📅 Мои смены",
        callback_data="my_shifts",
    )
    builder.button(
        text="➕ Добавить смену",
        callback_data="create_shift",
    )
    builder.button(
        text="📊 Статистика",
        callback_data="statistics",
    )
    builder.button(
        text="👥 Друзья",
        callback_data="friends",
    )
    builder.button(
        text="👤 Мой профиль",
        callback_data="my_profile",
    )

    builder.adjust(2, 2, 1)

    return builder.as_markup()