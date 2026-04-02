import logging

from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.config.content import resolve_schedule_dates
from app.repositories.booking import BookingRepository
from app.repositories.dates import DateRepository
from app.schemas.booking import BookingCreatedDTO, BookingPreviewDTO, UserBookingDTO
from app.services.notifications import NotificationService


class BookingError(Exception):
    """Base booking domain error."""


class DateNotAvailableError(BookingError):
    """Selected date is not available anymore."""


class TimeSlotUnavailableError(BookingError):
    """Selected time slot has already been booked."""


class InvalidTimeSlotError(BookingError):
    """Selected time slot is not part of configured slots."""


class BookingService:
    def __init__(
        self,
        *,
        session_factory: async_sessionmaker[AsyncSession],
        notification_service: NotificationService,
    ) -> None:
        self.session_factory = session_factory
        self.notification_service = notification_service
        self.logger = logging.getLogger(__name__)

    def _slot_map(self) -> dict:
        return resolve_schedule_dates()

    async def build_preview(self, *, date_id: int, time_slot: str) -> BookingPreviewDTO:
        async with self.session_factory() as session:
            date_repository = DateRepository(session)
            booking_repository = BookingRepository(session)

            date_slot = await date_repository.get_by_id(date_id)
            if date_slot is None or date_slot.available_slots <= 0:
                raise DateNotAvailableError("Date is fully booked")

            configured_slots = self._slot_map().get(date_slot.date, [])
            if time_slot not in configured_slots:
                raise InvalidTimeSlotError("Unsupported time slot")

            if await booking_repository.exists_for_slot(date_id, time_slot):
                raise TimeSlotUnavailableError("Time slot is already booked")

            return BookingPreviewDTO(date_id=date_slot.id, date=date_slot.date, time_slot=time_slot)

    async def create_booking(self, *, user_id: int, date_id: int, time_slot: str) -> BookingCreatedDTO:
        async with self.session_factory() as session:
            booking_repository = BookingRepository(session)
            date_repository = DateRepository(session)

            await booking_repository.begin_booking_transaction()
            try:
                date_slot = await date_repository.get_by_id(date_id)
                if date_slot is None or date_slot.available_slots <= 0:
                    raise DateNotAvailableError("Date is fully booked")

                configured_slots = self._slot_map().get(date_slot.date, [])
                if time_slot not in configured_slots:
                    raise InvalidTimeSlotError("Unsupported time slot")

                if await booking_repository.exists_for_slot(date_id, time_slot):
                    raise TimeSlotUnavailableError("Time slot is already booked")

                booking = await booking_repository.create_booking(
                    user_id=user_id,
                    date_id=date_id,
                    time_slot=time_slot,
                )
                await booking_repository.decrement_date_availability(date_slot)
                await session.commit()
            except IntegrityError as exc:
                await session.rollback()
                raise TimeSlotUnavailableError("Time slot is already booked") from exc
            except BookingError:
                await session.rollback()
                raise
            except Exception:
                await session.rollback()
                self.logger.exception("Unexpected error while creating booking")
                raise

        created_booking = BookingCreatedDTO(
            booking_id=booking.id,
            user_id=user_id,
            date_id=date_id,
            date=date_slot.date,
            time_slot=time_slot,
            created_at=booking.created_at,
        )
        await self.notification_service.notify_admin_about_booking(created_booking)
        return created_booking

    async def get_latest_user_booking(self, user_id: int) -> UserBookingDTO | None:
        async with self.session_factory() as session:
            repository = BookingRepository(session)
            bookings = await repository.list_user_bookings(user_id)
            if not bookings:
                return None

            booking = bookings[0]
            return UserBookingDTO(
                booking_id=booking.id,
                date=booking.date_slot.date,
                time_slot=booking.time_slot,
                created_at=booking.created_at,
            )
