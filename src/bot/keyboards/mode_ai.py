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

def get_ai_month_numbers() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    months = [
        ("Январь 1️⃣", 1),
        ("Февраль 2️⃣", 2),
        ("Март 3️⃣", 3),
        ("Апрель 4️⃣", 4),
        ("Май 5️⃣", 5),
        ("Июнь 6️⃣", 6),
        ("Июль 7️⃣", 7),
        ("Август 8️⃣", 8),
        ("Сентябрь 9️⃣", 9),
        ("Октябрь 🔟", 10),
        ("Ноябрь 1️⃣1️⃣", 11),
        ("Декабрь 1️⃣2️⃣", 12),
    ]

    for name, number in months:
        builder.button(
            text=name,
            callback_data=f"ai_month_{number}",
        )

    add_back_to_menu_button(builder)

    builder.adjust(3, 3, 3, 3, 1)

    return builder.as_markup()