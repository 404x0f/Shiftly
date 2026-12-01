import httpx
from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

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
        text=(
            "✏️ Изменение имени в графике\n\n"
            f"Текущее имя: {user['staff_name']}\n\n"
            "📝 Введите новое имя, под которым Вы указаны "
            "в рабочем графике."
        ),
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
        text=(
            "💰 Изменение часовой ставки\n\n"
            f"Текущая ставка: {user['hourly_rate']} ₽/час\n\n"
            "📝 Введите новую часовую ставку числом."
        ),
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
        await message.answer(
            "⚠️ Пожалуйста, введите новое имя."
        )
        return

    staff_name = message.text.strip()

    await process_user_update(
        message=message,
        state=state,
        data={"staff_name": staff_name},
        success_text="Имя в графике успешно изменено!",
        result_text=f"Новое имя: {staff_name}",
    )


@router.message(
    EditUserStates.waiting_for_edit_hourly_rate
)
async def process_hourly_rate(
    message: Message,
    state: FSMContext,
) -> None:
    if not message.text or not message.text.isdigit():
        await message.answer(
            "⚠️ Введите часовую ставку целым положительным числом."
        )
        return

    hourly_rate = int(message.text)

    if hourly_rate <= 0:
        await message.answer(
            "⚠️ Ставка должна быть больше нуля."
        )
        return

    await process_user_update(
        message=message,
        state=state,
        data={"hourly_rate": hourly_rate},
        success_text="Часовая ставка успешно изменена!",
        result_text=f"Новая ставка: {hourly_rate} ₽/час",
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
        await message.answer(
            "⚠️ Не удалось сохранить изменения. Попробуйте позже."
        )
        return

    except httpx.RequestError:
        await message.answer(
            "🔌 Сервис временно недоступен. Попробуйте позже."
        )
        return

    if user is None:
        await message.answer(
            "⚠️ Пользователь не найден."
        )
        await state.clear()
        return

    state_data = await state.get_data()
    await state.clear()

    await message.delete()

    await message.bot.edit_message_text(
        chat_id=state_data["chat_id"],
        message_id=state_data["message_id"],
        text=(
            f"✅ {success_text}\n\n"
            f"{result_text}\n\n"
            "📋 Выберите нужный раздел:"
        ),
        reply_markup=get_main_menu(),
    )
