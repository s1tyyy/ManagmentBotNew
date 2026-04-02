from aiogram.filters.callback_data import CallbackData


class DateSelectionCallback(CallbackData, prefix="date"):
    date_id: int


class TimeSelectionCallback(CallbackData, prefix="time"):
    date_id: int
    slot: str


class ConfirmBookingCallback(CallbackData, prefix="confirm"):
    action: str
