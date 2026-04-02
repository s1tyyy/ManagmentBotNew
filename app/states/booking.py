from aiogram.fsm.state import State, StatesGroup


class BookingStates(StatesGroup):
    waiting_for_confirmation = State()
