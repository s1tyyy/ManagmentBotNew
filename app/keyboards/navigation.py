from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def generate_navigation_kb(index: int, total: int) -> InlineKeyboardMarkup:
    buttons: list[list[InlineKeyboardButton]] = []

    row: list[InlineKeyboardButton] = []
    if index > 0:
        row.append(InlineKeyboardButton(text="⬅️", callback_data=f"p:left:{index}"))
    if index < total - 1:
        row.append(InlineKeyboardButton(text="➡️", callback_data=f"p:right:{index}"))

    if row:
        buttons.append(row)

    buttons.append([InlineKeyboardButton(text="Назад", callback_data="exit")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)
