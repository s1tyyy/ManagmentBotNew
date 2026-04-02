from aiogram import F, Router, types
from aiogram.filters import Command

from app.config.content import MAIN_BANNER, MENU_CAPTION
from app.container import ServiceContainer
from app.handlers.FAQ import faq
from app.handlers.money import money
from app.handlers.my_writes import my_writes
from app.handlers.peoples import peoples
from app.handlers.works import show_works
from app.handlers.writee import write
from app.keyboards.start import generate_menu_kb

router = Router()


@router.callback_query(F.data == "empty")
async def empty_cell(callback: types.CallbackQuery) -> None:
    await callback.answer()


@router.callback_query(F.data == "exit")
@router.message(Command("start"))
async def start_bot(update: types.Message | types.CallbackQuery) -> None:
    media = types.InputMediaPhoto(media=types.FSInputFile(MAIN_BANNER), caption=MENU_CAPTION)

    if isinstance(update, types.Message):
        await update.answer_photo(types.FSInputFile(MAIN_BANNER), caption=MENU_CAPTION, reply_markup=generate_menu_kb())
        return

    await update.message.edit_media(media, reply_markup=generate_menu_kb())
    await update.answer()


@router.callback_query(F.data.startswith("type:"))
async def type_info(callback: types.CallbackQuery, container: ServiceContainer) -> None:
    kind = callback.data.split(":")[-1]

    if kind == "1":
        await write(callback, container)
    elif kind == "2":
        await my_writes(callback, container)
    elif kind == "3":
        await faq(callback)
    elif kind == "4":
        await show_works(callback)
    elif kind == "5":
        await money(callback)
    elif kind == "6":
        await peoples(callback)
    else:
        await callback.answer("Произошла ошибка на нашей стороне, попробуйте ещё раз", show_alert=True)
