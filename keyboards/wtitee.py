from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

days = [["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"],
        ["•",  "•",  "•",  "•",  "•",  "•",  "•"],
        ["•",  "•",  "•",  "•",  "•",  "•",  "•"],
        ["•",  "•",  "•",  "•",  "•",  "•",  "•"],
        ["23",  "•",  "25",  "26",  "•",  "•",  "•"],
        ["30",  "•"],
        ["Назад"]]

have_time = {"23": ["13:00", "17:00"],
             "25": ["11:00", "13:00", "17:00"],
             "26": ["13:00"],
             "30": ["11:00", "17:00"]}

def generate_write_kb():
    kb = InlineKeyboardMarkup(inline_keyboard=[])
    
    for row in days:
        buttons = []
        
        for day in row:
            if day == "Назад":
                buttons.append(InlineKeyboardButton(
                            text=day,
                            callback_data="exit"
            )
        )
                break
            buttons.append(InlineKeyboardButton(
                            text=day,
                            callback_data=f"{"empty" if day == "•" else f"day:{day}"}"
            )
        )
        
        kb.inline_keyboard.append(buttons)
    

    return kb
