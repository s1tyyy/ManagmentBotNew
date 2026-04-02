from aiogram import Router, types

from app.config.content import BOOKINGS_BANNER, MY_BOOKING_TEMPLATE, NO_BOOKINGS_CAPTION
from app.container import ServiceContainer

router = Router()


async def my_writes(callback: types.CallbackQuery, container: ServiceContainer) -> None:
    booking = await container.booking_service.get_latest_user_booking(callback.from_user.id)

    if booking is not None:
        media = types.InputMediaPhoto(
            media=types.FSInputFile(BOOKINGS_BANNER),
            caption=MY_BOOKING_TEMPLATE.format(day=booking.date.day, time=booking.time_slot),
        )
    else:
        media = types.InputMediaPhoto(
            media=types.FSInputFile(BOOKINGS_BANNER),
            caption=NO_BOOKINGS_CAPTION,
        )

    await callback.message.edit_media(
        media,
        reply_markup=types.InlineKeyboardMarkup(
            inline_keyboard=[[types.InlineKeyboardButton(text="Назад", callback_data="exit")]]
        ),
    )
    await callback.answer()
