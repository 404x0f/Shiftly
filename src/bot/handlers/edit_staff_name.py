import httpx
from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from src.bot.api.client import api_client
from src.bot.keyboards.main_menu import get_main_menu
from src.bot.states.edit_user import EditUserStates

router = Router()


@router.callback_query(F.data == "edit_staff_name")
async def edit_staff_name(callback: CallbackQuery, state: FSMContext) -> None:
    telegram_id = callback.from_user.id

    user = await api_client.get_user(telegram_id)

    if user is None:
        await callback.answer("Пользователь не найден.", show_alert=True)
        return

    await state.set_state(
            EditUserStates.waiting_for_edit_stuff_name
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

@router.message(EditUserStates.waiting_for_edit_stuff_name)
async def process_staff_name(message: Message, state: FSMContext):
    if not message.text:
        await message.answer('⚠️ Пожалуйста, напишите.')
        return    

    telegram_id = message.from_user.id
    staff_name = message.text.strip()

    try:
        user = await api_client.edit_user(
            telegram_id=telegram_id,
            data={"staff_name": staff_name},
        )

    except httpx.HTTPStatusError:
        await message.answer(
            "⚠️ Не удалось изменить имя. Попробуйте позже."
        )
        return

    except httpx.RequestError:
        await message.answer(
            "🔌 Сервис временно недоступен. Попробуйте позже."
        )
        return

    if user is None:
        await message.answer("⚠️ Пользователь не найден.")
        await state.clear()
        return

    state_data = await state.get_data()

    await message.delete()

    # Редактируем исходное сообщение бота
    await message.bot.edit_message_text(
        chat_id=state_data["chat_id"],
        message_id=state_data["message_id"],
        text=(
            "✅ Имя в графике успешно изменено!\n\n"
            f"Новое имя: {user['staff_name']}\n\n"
            "📋 Выберите нужный раздел:"
        ),
        reply_markup=get_main_menu(),
    )