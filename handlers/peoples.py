from aiogram import Router, types, F

router = Router()

async def peoples(callback: types.CallbackQuery):
    photo2 = types.InputMediaPhoto(
            media=types.FSInputFile("banner6.png"), caption="Пока что здесь нет отзывов т.к. это демоверсия"
        )
    await callback.message.edit_media(photo2, reply_markup=(types.InlineKeyboardMarkup(inline_keyboard=[[types.InlineKeyboardButton(text="Назад", callback_data="exit")]])))