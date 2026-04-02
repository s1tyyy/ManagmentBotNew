from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from app.config.content import SUPPORT_URL


def generate_menu_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Записаться💅", callback_data="type:1"),
                InlineKeyboardButton(text="Мои записи📆", callback_data="type:2"),
            ],
            [
                InlineKeyboardButton(text="FAQ⁉️", callback_data="type:3"),
                InlineKeyboardButton(text="Работы мастера🥇", callback_data="type:4"),
            ],
            [
                InlineKeyboardButton(text="Прайс💵", callback_data="type:5"),
                InlineKeyboardButton(text="Отзывы🗣", callback_data="type:6"),
            ],
            [
                InlineKeyboardButton(text="Поддержка👨‍💻", url=SUPPORT_URL),
            ],
        ]
    )
