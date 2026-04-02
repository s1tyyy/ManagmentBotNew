from aiogram import F, Router, types

from app.config.content import WORK_IMAGES
from app.keyboards.navigation import generate_navigation_kb

router = Router()


async def show_works(callback: types.CallbackQuery) -> None:
    media = types.InputMediaPhoto(media=types.FSInputFile(WORK_IMAGES[0]))
    await callback.message.edit_media(media, reply_markup=generate_navigation_kb(0, len(WORK_IMAGES)))
    await callback.answer()


@router.callback_query(F.data.startswith("p:"))
async def works(callback: types.CallbackQuery) -> None:
    _, direction, position_raw = callback.data.split(":")
    position = int(position_raw)

    if direction == "right":
        position += 1
    elif direction == "left":
        position -= 1

    if position < 0:
        position = 0
    if position >= len(WORK_IMAGES):
        position = len(WORK_IMAGES) - 1

    media = types.InputMediaPhoto(media=types.FSInputFile(WORK_IMAGES[position]))
    await callback.message.edit_media(media, reply_markup=generate_navigation_kb(position, len(WORK_IMAGES)))
    await callback.answer()
