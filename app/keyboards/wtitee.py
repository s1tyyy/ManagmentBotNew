from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.config.content import build_calendar_rows, resolve_schedule_dates
from app.schemas.booking import AvailableDateDTO


def generate_write_kb(available_dates: list[AvailableDateDTO]) -> InlineKeyboardMarkup:
    available_days = {item.date.day: item.id for item in available_dates}
    target_date = next(iter(resolve_schedule_dates().keys()))
    rows = build_calendar_rows(available_days, target_date)

    keyboard = InlineKeyboardMarkup(inline_keyboard=[])
    for row in rows:
        buttons: list[InlineKeyboardButton] = []
        for value in row:
            if value == "Назад":
                buttons.append(InlineKeyboardButton(text=value, callback_data="exit"))
            elif value in {"Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"}:
                buttons.append(InlineKeyboardButton(text=value, callback_data="empty"))
            elif value == "•":
                buttons.append(InlineKeyboardButton(text=value, callback_data="empty"))
            else:
                buttons.append(
                    InlineKeyboardButton(
                        text=value,
                        callback_data=f"day:{available_days[int(value)]}",
                    )
                )
        keyboard.inline_keyboard.append(buttons)
    return keyboard
