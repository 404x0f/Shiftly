from aiogram import F, Router
from aiogram.types import CallbackQuery

from src.bot.all_texts import BotTexts
from src.bot.keyboards.mode_ai import get_ai_month_keyboard, get_ai_month_numbers

router = Router()


@router.callback_query(F.data == "shift_mode_ai")
async def shift_mode_ai(callback: CallbackQuery):
    await callback.message.edit_text(
        text=BotTexts.SHIFT_MODE_AI,
        reply_markup=get_ai_month_keyboard(),
    )

@router.callback_query(F.data == "ai_select_month")
async def shift_mode_ai_select_month(callback: CallbackQuery):
    await callback.message.edit_text(
        text=BotTexts.AI_SELECT_MONTH,
        reply_markup=get_ai_month_numbers(),
    )

@router.callback_query(F.data == "ai_continue_current_month")
async def shift_mode_ai_continue_current_month(callback: CallbackQuery):
    await callback.message.edit_text(
        text=BotTexts.AI_CONTINUE_CURRENT_MONTH,
        reply_markup=get_ai_month_keyboard(),
    )