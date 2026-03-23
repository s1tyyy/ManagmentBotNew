from aiogram import Router, types, F
from aiogram.types import InputMediaPhoto, FSInputFile

from keyboards.wtitee import generate_write_kb, have_time
from keyboards.times import generate_times_kb


router = Router()

@router.callback_query(F.data == "dates")
async def write(update: types.Message | types.CallbackQuery):
    photo = InputMediaPhoto(
        media=FSInputFile("banner2.png"), caption="Выбери день"
    )
    await update.message.edit_media(photo, reply_markup=generate_write_kb())
    

@router.callback_query(F.data.startswith("day:"))
async def day_info(callback: types.CallbackQuery):
    day = callback.data.split(":")[-1]
    time = have_time.get(day)
    
    photo = InputMediaPhoto(
        media=FSInputFile("banner2.png"), caption="Выберите время для записи"
    )
    await callback.message.edit_media(photo, reply_markup=generate_times_kb(day, time))
    