from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from app.config.content import resolve_schedule_dates
from app.repositories.booking import BookingRepository
from app.repositories.dates import DateRepository
from app.schemas.booking import AvailableDateDTO


class DateService:
    def __init__(self, *, session_factory: async_sessionmaker[AsyncSession]) -> None:
        self.session_factory = session_factory

    def _slot_map(self) -> dict:
        return resolve_schedule_dates()

    async def list_available_dates(self) -> list[AvailableDateDTO]:
        async with self.session_factory() as session:
            repository = DateRepository(session)
            dates = await repository.list_available_dates()
            return [
                AvailableDateDTO(id=item.id, date=item.date, available_slots=item.available_slots)
                for item in dates
            ]

    async def list_available_time_slots(self, date_id: int) -> list[str]:
        async with self.session_factory() as session:
            date_repository = DateRepository(session)
            booking_repository = BookingRepository(session)

            date_slot = await date_repository.get_by_id(date_id)
            if date_slot is None or date_slot.available_slots <= 0:
                return []

            configured_slots = self._slot_map().get(date_slot.date, [])
            booked_slots = {booking.time_slot for booking in await booking_repository.list_bookings_for_date(date_id)}
            return [slot for slot in configured_slots if slot not in booked_slots]
