from aiogram.utils.keyboard import InlineKeyboardBuilder


def add_back_to_menu_button(builder: InlineKeyboardBuilder) -> None:
    builder.button(
        text="⬅️ Назад",
        callback_data="back_to_menu",
    )