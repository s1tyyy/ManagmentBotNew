from aiogram import Router, types

from app.config.content import REVIEWS_BANNER, REVIEWS_CAPTION

router = Router()


async def peoples(callback: types.CallbackQuery) -> None:
    media = types.InputMediaPhoto(media=types.FSInputFile(REVIEWS_BANNER), caption=REVIEWS_CAPTION)
    await callback.message.edit_media(
        media,
        reply_markup=types.InlineKeyboardMarkup(
            inline_keyboard=[[types.InlineKeyboardButton(text="Назад", callback_data="exit")]]
        ),
    )
    await callback.answer()
