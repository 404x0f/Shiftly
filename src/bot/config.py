from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from src.bot.handlers import (
    back_to_menu_router,
    create_shift_router,
    edit_user_router,
    my_profile_router,
    start_router,
    shift_mode_ai_router
)
from src.core.settings import settings

bot = Bot(token=settings.telegram_bot_token)
dp = Dispatcher(storage=MemoryStorage())

dp.include_router(start_router)
dp.include_router(my_profile_router)
dp.include_router(back_to_menu_router)
dp.include_router(edit_user_router)
dp.include_router(create_shift_router)
dp.include_router(shift_mode_ai_router)