from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from src.bot.keyboards.common import add_back_to_menu_button


def get_ai_month_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    builder.button(
        text="📅 Выбрать месяц",
        callback_data="ai_select_month",
    )
    builder.button(
        text="▶️ Продолжить",
        callback_data="ai_continue_current_month",
    )

    add_back_to_menu_button(builder)

    builder.adjust(2, 1)

    return builder.as_markup()