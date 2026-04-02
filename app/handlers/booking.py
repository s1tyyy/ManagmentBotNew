import logging

from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from app.callbacks.booking import ConfirmBookingCallback, DateSelectionCallback, TimeSelectionCallback
from app.container import ServiceContainer
from app.keyboards.booking import confirmation_keyboard, confirmation_text, dates_keyboard, time_slots_keyboard
from app.services.booking import BookingError, DateNotAvailableError, TimeSlotUnavailableError
from app.states.booking import BookingStates

router = Router()
logger = logging.getLogger(__name__)


@router.message(CommandStart())
async def start_command(message: Message, container: ServiceContainer, state: FSMContext) -> None:
    await state.clear()
    dates = await container.date_service.list_available_dates()
    if not dates:
        await message.answer("No available booking dates right now. Please try again later.")
        return

    await message.answer("Choose an available date:", reply_markup=dates_keyboard(dates))


@router.callback_query(DateSelectionCallback.filter())
async def choose_date(
    callback: CallbackQuery,
    callback_data: DateSelectionCallback,
    container: ServiceContainer,
) -> None:
    time_slots = await container.date_service.list_available_time_slots(callback_data.date_id)
    if not time_slots:
        await callback.answer("This date is no longer available.", show_alert=True)
        await callback.message.edit_text("That date is already fully booked. Use /start to refresh.")
        return

    await callback.message.edit_text(
        "Choose a free time slot:",
        reply_markup=time_slots_keyboard(callback_data.date_id, time_slots),
    )
    await callback.answer()


@router.callback_query(TimeSelectionCallback.filter())
async def choose_time(
    callback: CallbackQuery,
    callback_data: TimeSelectionCallback,
    container: ServiceContainer,
    state: FSMContext,
) -> None:
    try:
        preview = await container.booking_service.build_preview(
            date_id=callback_data.date_id,
            time_slot=callback_data.slot,
        )
    except (DateNotAvailableError, TimeSlotUnavailableError):
        await callback.answer("That slot was just taken. Please choose another one.", show_alert=True)
        return

    await state.set_state(BookingStates.waiting_for_confirmation)
    await state.update_data(date_id=preview.date_id, time_slot=preview.time_slot)
    await callback.message.edit_text(
        confirmation_text(preview),
        reply_markup=confirmation_keyboard(),
    )
    await callback.answer()


@router.callback_query(ConfirmBookingCallback.filter(F.action == "no"))
async def cancel_confirmation(callback: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await callback.message.edit_text("Booking cancelled. Use /start to begin again.")
    await callback.answer()


@router.callback_query(ConfirmBookingCallback.filter(F.action == "yes"))
async def confirm_booking(
    callback: CallbackQuery,
    state: FSMContext,
    container: ServiceContainer,
) -> None:
    state_data = await state.get_data()
    date_id = state_data.get("date_id")
    time_slot = state_data.get("time_slot")

    if date_id is None or time_slot is None or callback.from_user is None:
        await state.clear()
        await callback.message.edit_text("Booking session expired. Use /start to try again.")
        await callback.answer()
        return

    try:
        created = await container.booking_service.create_booking(
            user_id=callback.from_user.id,
            date_id=int(date_id),
            time_slot=str(time_slot),
        )
    except BookingError:
        await state.clear()
        await callback.message.edit_text("Sorry, that slot is no longer available. Use /start to choose again.")
        await callback.answer()
        return

    logger.info(
        "Booking created: booking_id=%s user_id=%s date_id=%s slot=%s",
        created.booking_id,
        created.user_id,
        created.date_id,
        created.time_slot,
    )
    await state.clear()
    await callback.message.edit_text(
        "Booking confirmed!\n"
        f"Date: <b>{created.date.isoformat()}</b>\n"
        f"Time: <b>{created.time_slot}</b>"
    )
    await callback.answer()
