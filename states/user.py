from aiogram.fsm.state import StatesGroup, State


class UsernameState(StatesGroup):
    phone_number = State()

