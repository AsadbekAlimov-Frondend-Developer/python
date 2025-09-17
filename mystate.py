from aiogram.fsm.state import State, StatesGroup

class AdminMessageState(StatesGroup):
    message = State()
