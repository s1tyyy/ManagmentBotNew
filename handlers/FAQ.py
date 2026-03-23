from aiogram import Router, types, F

router = Router()

async def faq(callback: types.CallbackQuery):
    photo2 = types.InputMediaPhoto(
                media=types.FSInputFile("banner4.png"), caption="Здесь будут появляться самые"
                                                                "часто задаваемые вопросы клиентов❓\n\n"
                                                                "Если кратко, бот🤖\nоздан для облегчения"
                                                                "работы мастера и помогает клиентам быстро"
                                                                "и легко записывать и не забывать о своей записи😊"
            )
    await callback.message.edit_media(photo2, reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[[types.InlineKeyboardButton(text="Назад", callback_data="exit")]]))