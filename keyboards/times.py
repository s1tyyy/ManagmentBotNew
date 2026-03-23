from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def generate_times_kb(day, time):
    kb = InlineKeyboardMarkup(inline_keyboard=[])
    x = -1
    
    for t in time:
        x += 1
        kb.inline_keyboard.append([
            InlineKeyboardButton(
                text=t,
                callback_data=f"time:{day}:{x}"
            )
        ])
    kb.inline_keyboard.append([InlineKeyboardButton(text="Назад", callback_data="dates")])
    
    return kb
