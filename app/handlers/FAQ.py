from aiogram import Router, types

from app.config.content import FAQ_BANNER, FAQ_CAPTION

router = Router()


async def faq(callback: types.CallbackQuery) -> None:
    media = types.InputMediaPhoto(media=types.FSInputFile(FAQ_BANNER), caption=FAQ_CAPTION)
    await callback.message.edit_media(
        media,
        reply_markup=types.InlineKeyboardMarkup(
            inline_keyboard=[[types.InlineKeyboardButton(text="Назад", callback_data="exit")]]
        ),
    )
    await callback.answer()
