from collections.abc import Sequence
from datetime import date

from sqlalchemy import Select, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models import DateSlot


class DateRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def list_available_dates(self) -> Sequence[DateSlot]:
        stmt: Select[tuple[DateSlot]] = (
            select(DateSlot)
            .where(DateSlot.available_slots > 0)
            .order_by(DateSlot.date.asc())
        )
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def get_by_id(self, date_id: int) -> DateSlot | None:
        return await self.session.get(DateSlot, date_id)

    async def get_by_day(self, booking_date: date) -> DateSlot | None:
        stmt: Select[tuple[DateSlot]] = select(DateSlot).where(DateSlot.date == booking_date)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()
