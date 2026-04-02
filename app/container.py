from dataclasses import dataclass

from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession

from app.config.settings import Settings
from app.services.booking import BookingService
from app.services.dates import DateService


@dataclass(slots=True)
class ServiceContainer:
    settings: Settings
    session_factory: async_sessionmaker[AsyncSession]
    date_service: DateService
    booking_service: BookingService
