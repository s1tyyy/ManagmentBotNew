from aiogram import Router, types, F
from aiogram.filters import Command

from handlers.writee import write
from handlers.my_writes import my_writes
from handlers.FAQ import faq
from handlers.works import works
from handlers.money import money
from handlers.peoples import peoples

from keyboards.wtitee import have_time
from keyboards.start import generate_menu_kb

from config import writes

router = Router()

@router.callback_query(F.data.startswith("time:"))
@router.callback_query(F.data == "exit")
@router.message(Command("start"))
async def start_bot(update: types.Message | types.CallbackQuery):
    if isinstance(update, types.Message):
        photo = types.FSInputFile("banner.png")
        await update.answer_photo(photo,
                                caption="Выбери услугу",
                                reply_markup=generate_menu_kb())
    elif update.data.split(":")[0] == "time":
        photo2 = types.InputMediaPhoto(
            media=types.FSInputFile("banner.png"), caption="Выбери услугу"
        )
        await update.message.edit_media(photo2, reply_markup=generate_menu_kb())
        day = update.data.split(":")[1]
        index = int(update.data.split(":")[-1])
        time = have_time.get(day)[index]
        writes[day] = time
        await update.answer(f"Вы успешно записаны {day}-ого на {time} часов")
    else:
        photo2 = types.InputMediaPhoto(
            media=types.FSInputFile("banner.png"), caption="Выбери услугу"
        )
        await update.message.edit_media(photo2, reply_markup=generate_menu_kb())
    
@router.callback_query(F.data.startswith("type:"))
async def type_info(callback: types.CallbackQuery):
    type = callback.data.split(":")[-1]
    
    if type == "1":
        await write(callback)
    elif type == "2":
        await my_writes(callback) 
    elif type == "3":
        await faq(callback)
    elif type == "4":
        await works(callback)
    elif type == "5":
        await money(callback)
    elif type == "6":
        await peoples(callback)
    else:
        await callback.answer("Произошла ошибка на нашей стороне, попробуйте ещё раз")
        await start_bot()