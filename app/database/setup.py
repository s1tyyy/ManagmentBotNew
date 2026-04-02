from datetime import date, timedelta

from sqlalchemy import select
from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession

from app.config.content import resolve_schedule_dates
from app.database.base import Base
from app.database.models import DateSlot


async def initialize_database(session_factory: async_sessionmaker[AsyncSession]) -> None:
    engine = session_factory.kw["bind"]
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def seed_demo_dates(
    session_factory: async_sessionmaker[AsyncSession],
    *,
    days: int = 7,
    total_slots: int = 7,
) -> None:
    async with session_factory() as session:
        result = await session.execute(select(DateSlot.id).limit(1))
        if result.scalar_one_or_none() is not None:
            return

        today = date.today()
        for offset in range(days):
            session.add(
                DateSlot(
                    date=today + timedelta(days=offset),
                    total_slots=total_slots,
                    available_slots=total_slots,
                )
            )

        await session.commit()


async def sync_configured_dates(session_factory: async_sessionmaker[AsyncSession]) -> None:
    configured_dates = resolve_schedule_dates()

    async with session_factory() as session:
        for booking_date, slots in configured_dates.items():
            existing = await session.execute(select(DateSlot).where(DateSlot.date == booking_date))
            date_slot = existing.scalar_one_or_none()

            if date_slot is None:
                session.add(
                    DateSlot(
                        date=booking_date,
                        total_slots=len(slots),
                        available_slots=len(slots),
                    )
                )
                continue

            if date_slot.total_slots != len(slots):
                already_booked = max(date_slot.total_slots - date_slot.available_slots, 0)
                date_slot.total_slots = len(slots)
                date_slot.available_slots = max(len(slots) - already_booked, 0)

        await session.commit()
