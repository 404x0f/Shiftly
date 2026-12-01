import httpx
from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from src.bot.all_texts import BotTexts
from src.bot.api.client import api_client
from src.bot.keyboards.main_menu import get_main_menu
from src.bot.states.registration import RegistrationStates

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    telegram_user = message.from_user

    if telegram_user is None:
        return None # TODO: Поменять это!!!

    await state.clear()

    try:
        user = await api_client.get_user(telegram_user.id)
    except httpx.HTTPStatusError as exc:
        await message.answer(
            BotTexts.API_ERROR.format(
                status_code=exc.response.status_code
            )
        )
        return

    except httpx.RequestError:
        await message.answer(BotTexts.SERVICE_UNAVAILABLE)
        return

    if user is not None:
        await message.answer(
            text=BotTexts.welcome_back(telegram_user.first_name),
            reply_markup=get_main_menu(),
        )
        return

    await state.update_data(
        telegram_id=telegram_user.id,
        username=telegram_user.username,
    )

    await state.set_state(
        RegistrationStates.waiting_for_hourly_rate
    )

    await message.answer(
        text=BotTexts.welcome(telegram_user.first_name)
    )

@router.message(RegistrationStates.waiting_for_hourly_rate)
async def process_hourly_rate(message: Message, state: FSMContext):
    if not message.text or not message.text.isdigit():
        await message.answer(BotTexts.INVALID_HOURLY_RATE)
        return

    hourly_rate = int(message.text)

    await state.update_data(
        hourly_rate=hourly_rate
    )
    await state.set_state(
        RegistrationStates.waiting_staff_name
    )

    await message.answer(
        text=BotTexts.hourly_rate_saved(hourly_rate)
    )

@router.message(RegistrationStates.waiting_staff_name)
async def process_staff_name(message: Message, state: FSMContext):
    if not message.text:
        await message.answer(BotTexts.INVALID_STAFF_NAME)
        return    

    staff_name = str(message.text)

    user_data = await state.get_data()

    data = {
        **user_data,
        'staff_name': staff_name
    }

    try:
        await api_client.registration_user(data=data)

    except httpx.HTTPStatusError as exc:
        await message.answer(BotTexts.REGISTRATION_ERROR.format(
                status_code=exc.response.status_code
            )
        )
        return

    except httpx.RequestError:
        await message.answer(BotTexts.SERVICE_UNAVAILABLE)
        return

    await state.clear()

    await message.answer(
        text=BotTexts.REGISTRATION_SUCCESS,
        reply_markup=get_main_menu(),
    )