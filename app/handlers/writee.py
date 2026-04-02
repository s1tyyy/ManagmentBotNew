from aiogram import F, Router, types

from app.config.content import BOOKING_SUCCESS_TEMPLATE, DATES_BANNER, DATES_CAPTION, MAIN_BANNER, MENU_CAPTION, TIMES_CAPTION
from app.container import ServiceContainer
from app.keyboards.start import generate_menu_kb
from app.keyboards.times import generate_times_kb
from app.keyboards.wtitee import generate_write_kb
from app.services.booking import BookingError

router = Router()


@router.callback_query(F.data == "dates")
async def write(update: types.CallbackQuery, container: ServiceContainer) -> None:
    available_dates = await container.date_service.list_available_dates()
    photo = types.InputMediaPhoto(media=types.FSInputFile(DATES_BANNER), caption=DATES_CAPTION)

    if not available_dates:
        await update.message.edit_media(photo)
        await update.message.answer("Свободных дней для записи пока нет😔")
        await update.answer()
        return

    await update.message.edit_media(photo, reply_markup=generate_write_kb(available_dates))
    await update.answer()


@router.callback_query(F.data.startswith("day:"))
async def day_info(callback: types.CallbackQuery, container: ServiceContainer) -> None:
    date_id = int(callback.data.split(":")[-1])
    time_slots = await container.date_service.list_available_time_slots(date_id)

    if not time_slots:
        await callback.answer("На этот день больше нет свободного времени", show_alert=True)
        return

    photo = types.InputMediaPhoto(media=types.FSInputFile(DATES_BANNER), caption=TIMES_CAPTION)
    await callback.message.edit_media(photo, reply_markup=generate_times_kb(date_id, time_slots))
    await callback.answer()


@router.callback_query(F.data.startswith("time:"))
async def create_booking(callback: types.CallbackQuery, container: ServiceContainer) -> None:
    _, date_id, time_slot = callback.data.split(":", maxsplit=2)

    try:
        created = await container.booking_service.create_booking(
            user_id=callback.from_user.id,
            date_id=int(date_id),
            time_slot=time_slot,
        )
    except BookingError:
        await callback.answer("Это время уже занято, выберите другое", show_alert=True)
        return

    photo = types.InputMediaPhoto(media=types.FSInputFile(MAIN_BANNER), caption=MENU_CAPTION)
    await callback.message.edit_media(photo, reply_markup=generate_menu_kb())
    await callback.answer(BOOKING_SUCCESS_TEMPLATE.format(day=created.date.day, time=created.time_slot))
