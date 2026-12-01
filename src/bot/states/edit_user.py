from aiogram.fsm.state import State, StatesGroup


class EditUserStates(StatesGroup):
    waiting_for_edit_stuff_name = State()
    waiting_for_edit_hourly_rate = State()