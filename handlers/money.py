from aiogram import Router, types, F

router = Router()

async def money(callback: types.CallbackQuery):
    photo2 = types.InputMediaPhoto(
            media=types.FSInputFile("banner5.png"), caption="Маникюр без покрытия - 650₽\n"
                                                            "Маникюр + покрытие гель лак - 1500₽\n\n"
                                                            "Наращивание ногтей - 2000₽\n"
                                                            "Каждые 0.5 см - 200₽\n\n"
                                                            "Дизайн на всех ноготках\n"
                                                            "--------------------------------------------------\n"
                                                            "Френч - 200₽\n"
                                                            "Втирка - 150₽"
        )
    await callback.message.edit_media(photo2, reply_markup=(types.InlineKeyboardMarkup(inline_keyboard=[[types.InlineKeyboardButton(text="Назад", callback_data="exit")]])))