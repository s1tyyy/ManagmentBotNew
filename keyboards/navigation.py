from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def generate_navigation_kb(index, total):
    buttons = []

    row = []
    if index > 0:
        row.append(InlineKeyboardButton(
            text="⬅️",
            callback_data=f"p:left:{index}"
        ))

    if index < total - 1:
        row.append(InlineKeyboardButton(
            text="➡️",
            callback_data=f"p:right:{index}"
        ))

    buttons.append(row)

    buttons.append([
        InlineKeyboardButton(text="Назад", callback_data="exit")
    ])

    return InlineKeyboardMarkup(inline_keyboard=buttons)