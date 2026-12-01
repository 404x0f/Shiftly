from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from src.bot.keyboards.common import add_back_to_menu_button


def get_create_shift_menu() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    builder.button(
        text="🤖 С помощью ИИ",
        callback_data="shift_mode_ai",
    )
    builder.button(
        text="📅 Вручную",
        callback_data="shift_mode_manual",
    )
    builder.button(
        text="✍️ По шаблону",
        callback_data="shift_mode_text",
    )

    add_back_to_menu_button(builder)

    builder.adjust(1)

    return builder.as_markup()