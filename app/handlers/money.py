from aiogram import Router, types

from app.config.content import PRICE_BANNER, PRICE_CAPTION

router = Router()


async def money(callback: types.CallbackQuery) -> None:
    media = types.InputMediaPhoto(media=types.FSInputFile(PRICE_BANNER), caption=PRICE_CAPTION)
    await callback.message.edit_media(
        media,
        reply_markup=types.InlineKeyboardMarkup(
            inline_keyboard=[[types.InlineKeyboardButton(text="Назад", callback_data="exit")]]
        ),
    )
    await callback.answer()
