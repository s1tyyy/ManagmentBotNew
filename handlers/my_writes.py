from aiogram import Router, types, F

from config import writes

router = Router()

async def my_writes(callback: types.CallbackQuery):
    if writes != {}:
        key = next(iter(writes))
        photo2 = types.InputMediaPhoto(
                media=types.FSInputFile("banner3.png"), caption=f"У вас есть запись {key}-ого на {writes[key]}⌛️"
            )
        await callback.message.edit_media(photo2, reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[[types.InlineKeyboardButton(text="Назад", callback_data="exit")]]))
    else:
        photo2 = types.InputMediaPhoto(
                media=types.FSInputFile("banner3.png"), caption="К сожалению у вас нет ближайших записей😔"
            )
        await callback.message.edit_media(photo2, reply_markup=types.InlineKeyboardMarkup(inline_keyboard=[[types.InlineKeyboardButton(text="Назад", callback_data="exit")]]))