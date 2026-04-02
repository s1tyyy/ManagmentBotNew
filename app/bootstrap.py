import asyncio
import logging

from aiogram import Bot, Dispatcher

from app.config.settings import Settings
from app.container import ServiceContainer
from app.database.setup import initialize_database, sync_configured_dates
from app.database.session import create_session_factory
from app.handlers.errors import router as error_router
from app.handlers.FAQ import router as faq_router
from app.handlers.money import router as money_router
from app.handlers.my_writes import router as my_writes_router
from app.handlers.peoples import router as people_router
from app.handlers.start import router as start_router
from app.handlers.works import router as works_router
from app.handlers.writee import router as write_router
from app.services.booking import BookingService
from app.services.dates import DateService
from app.services.notifications import NotificationService
from app.utils.logging import configure_logging


def build_container(settings: Settings, bot: Bot) -> ServiceContainer:
    session_factory = create_session_factory(settings.database_url)
    notification_service = NotificationService(bot=bot, admin_id=settings.admin_id)

    return ServiceContainer(
        settings=settings,
        session_factory=session_factory,
        date_service=DateService(session_factory=session_factory),
        booking_service=BookingService(
            session_factory=session_factory,
            notification_service=notification_service,
        ),
    )


def register_routers(dp: Dispatcher) -> None:
    dp.include_router(error_router)
    dp.include_router(start_router)
    dp.include_router(write_router)
    dp.include_router(my_writes_router)
    dp.include_router(faq_router)
    dp.include_router(works_router)
    dp.include_router(money_router)
    dp.include_router(people_router)


async def bootstrap_demo_data(settings: Settings) -> None:
    configure_logging(settings.log_level)
    session_factory = create_session_factory(settings.database_url)
    await initialize_database(session_factory)
    await sync_configured_dates(session_factory)
    logging.getLogger(__name__).info("Database initialized and configured dates synced")


def run_bootstrap() -> None:
    from app.config.settings import get_settings

    asyncio.run(bootstrap_demo_data(get_settings()))


if __name__ == "__main__":
    run_bootstrap()
