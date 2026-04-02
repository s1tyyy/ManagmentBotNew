from collections.abc import Sequence

from sqlalchemy import Select, select, text
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models import Booking, DateSlot


class BookingRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def begin_booking_transaction(self) -> None:
        dialect_name = self.session.bind.dialect.name if self.session.bind is not None else ""
        if dialect_name == "sqlite":
            # SQLite needs an immediate transaction to lock writes early and avoid race conditions.
            await self.session.execute(text("BEGIN IMMEDIATE"))

    async def list_bookings_for_date(self, date_id: int) -> Sequence[Booking]:
        stmt: Select[tuple[Booking]] = select(Booking).where(Booking.date_id == date_id)
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def exists_for_slot(self, date_id: int, time_slot: str) -> bool:
        stmt = select(Booking.id).where(
            Booking.date_id == date_id,
            Booking.time_slot == time_slot,
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none() is not None

    async def get_user_booking_for_slot(self, user_id: int, date_id: int, time_slot: str) -> Booking | None:
        stmt: Select[tuple[Booking]] = select(Booking).where(
            Booking.user_id == user_id,
            Booking.date_id == date_id,
            Booking.time_slot == time_slot,
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def list_user_bookings(self, user_id: int) -> Sequence[Booking]:
        stmt: Select[tuple[Booking]] = (
            select(Booking)
            .options(selectinload(Booking.date_slot))
            .join(Booking.date_slot)
            .where(Booking.user_id == user_id)
            .order_by(DateSlot.date.asc(), Booking.created_at.desc())
        )
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def create_booking(self, *, user_id: int, date_id: int, time_slot: str) -> Booking:
        booking = Booking(user_id=user_id, date_id=date_id, time_slot=time_slot)
        self.session.add(booking)
        await self.session.flush()
        await self.session.refresh(booking)
        return booking

    async def decrement_date_availability(self, date_slot: DateSlot) -> None:
        date_slot.available_slots -= 1
        await self.session.flush()
