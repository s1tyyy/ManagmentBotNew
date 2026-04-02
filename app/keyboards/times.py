from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def generate_times_kb(date_id: int, time_slots: list[str]) -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardMarkup(inline_keyboard=[])
    for slot in time_slots:
        keyboard.inline_keyboard.append(
            [
                InlineKeyboardButton(
                    text=slot,
                    callback_data=f"time:{date_id}:{slot}",
                )
            ]
        )
    keyboard.inline_keyboard.append([InlineKeyboardButton(text="Назад", callback_data="dates")])
    return keyboard
