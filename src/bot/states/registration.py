from aiogram.fsm.state import State, StatesGroup


class RegistrationStates(StatesGroup):
    waiting_for_hourly_rate = State()
    waiting_staff_name = State()