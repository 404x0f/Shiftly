import httpx
from aiogram import F, Bot, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from src.bot.all_texts import BotTexts
from src.bot.api.client import api_client
from src.bot.keyboards.main_menu import get_main_menu
from src.bot.states.edit_user import EditUserStates

router = Router()


@router.callback_query(F.data == "edit_staff_name")
async def edit_staff_name(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    telegram_id = callback.from_user.id

    try:
        user = await api_client.get_user(telegram_id)
    except httpx.HTTPError:
        await callback.answer(
            "Не удалось получить профиль.",
            show_alert=True,
        )
        return

    if user is None:
        await callback.answer(
            "Пользователь не найден.",
            show_alert=True,
        )
        return

    await state.set_state(
        EditUserStates.waiting_for_edit_staff_name
    )

    await state.update_data(
        message_id=callback.message.message_id,
        chat_id=callback.message.chat.id,
    )

    await callback.message.edit_text(
        text=BotTexts.edit_staff_name(user['staff_name']),
    )

    await callback.answer()


@router.callback_query(F.data == "edit_hourly_rate")
async def edit_hourly_rate(
    callback: CallbackQuery,
    state: FSMContext,
) -> None:
    telegram_id = callback.from_user.id

    try:
        user = await api_client.get_user(telegram_id)
    except httpx.HTTPError:
        await callback.answer(
            "Не удалось получить профиль.",
            show_alert=True,
        )
        return

    if user is None:
        await callback.answer(
            "Пользователь не найден.",
            show_alert=True,
        )
        return

    await state.set_state(
        EditUserStates.waiting_for_edit_hourly_rate
    )

    await state.update_data(
        message_id=callback.message.message_id,
        chat_id=callback.message.chat.id,
    )

    await callback.message.edit_text(
        text=BotTexts.edit_hourly_rate(user['hourly_rate']),
    )

    await callback.answer()


@router.message(
    EditUserStates.waiting_for_edit_staff_name
)
async def process_staff_name(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text or not message.text.strip():
        await message.answer(BotTexts.INVALID_NEW_STAFF_NAME)
        return

    staff_name = message.text.strip()

    await process_user_update(
        message=message,
        state=state,
        data={"staff_name": staff_name},
        success_text=BotTexts.STAFF_NAME_UPDATED_SUCCESS,
        result_text=BotTexts.STAFF_NAME_RESULT.format(staff_name=staff_name),
    )


@router.message(
    EditUserStates.waiting_for_edit_hourly_rate
)
async def process_hourly_rate(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text or not message.text.isdigit():
        await message.answer(BotTexts.INVALID_HOURLY_RATE)
        return

    hourly_rate = int(message.text)

    if hourly_rate <= 0:
        await message.answer(BotTexts.HOURLY_RATE_MUST_BE_POSITIVE)
        return

    await process_user_update(
        message=message,
        state=state,
        data={"hourly_rate": hourly_rate},
        success_text=BotTexts.HOURLY_RATE_UPDATED_SUCCESS,
        result_text=BotTexts.HOURLY_RATE_RESULT.format(hourly_rate=hourly_rate),
    )


async def process_user_update(
    message: Message,
    state: FSMContext,
    data: dict,
    success_text: str,
    result_text: str,
) -> None:
    telegram_id = message.from_user.id

    try:
        user = await api_client.edit_user(
            telegram_id=telegram_id,
            data=data,
        )

    except httpx.HTTPStatusError:
        await message.answer(BotTexts.SAVE_CHANGES_ERROR)
        return

    except httpx.RequestError:
        await message.answer(BotTexts.SERVICE_UNAVAILABLE)
        return

    if user is None:
        await message.answer(BotTexts.USER_NOT_FOUND)
        await state.clear()
        return

    state_data = await state.get_data()
    await state.clear()

    await message.delete()

    await message.bot.edit_message_text(
        chat_id=state_data["chat_id"],
        message_id=state_data["message_id"],
        text=BotTexts.PROFILE_UPDATE_RESULT.format(success_text=success_text,
                                                   result_text=result_text),
        reply_markup=get_main_menu(),
    )
