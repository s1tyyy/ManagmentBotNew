from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from app.callbacks.booking import ConfirmBookingCallback, DateSelectionCallback, TimeSelectionCallback
from app.schemas.booking import AvailableDateDTO, BookingPreviewDTO


def dates_keyboard(dates: list[AvailableDateDTO]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for item in dates:
        builder.row(
            InlineKeyboardButton(
                text=f"{item.date.isoformat()} ({item.available_slots} left)",
                callback_data=DateSelectionCallback(date_id=item.id).pack(),
            )
        )
    return builder.as_markup()


def time_slots_keyboard(date_id: int, time_slots: list[str]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for slot in time_slots:
        builder.button(
            text=slot,
            callback_data=TimeSelectionCallback(date_id=date_id, slot=slot).pack(),
        )
    builder.adjust(3)
    return builder.as_markup()


def confirmation_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="Confirm booking", callback_data=ConfirmBookingCallback(action="yes").pack())
    builder.button(text="Cancel", callback_data=ConfirmBookingCallback(action="no").pack())
    builder.adjust(1)
    return builder.as_markup()


def confirmation_text(preview: BookingPreviewDTO) -> str:
    return (
        "Please confirm your booking:\n"
        f"Date: <b>{preview.date.isoformat()}</b>\n"
        f"Time: <b>{preview.time_slot}</b>"
    )
