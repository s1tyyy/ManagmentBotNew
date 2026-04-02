import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from app.bootstrap import build_container, register_routers
from app.config.settings import Settings, get_settings
from app.database.setup import initialize_database, sync_configured_dates
from app.middlewares.services import ServicesMiddleware
from app.utils.logging import configure_logging


async def start_bot(settings: Settings) -> None:
    if not settings.bot_token:
        raise ValueError("BOT_TOKEN is not configured. Add it to your .env file before starting the bot.")

    configure_logging(settings.log_level)
    logger = logging.getLogger(__name__)

    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()

    container = build_container(settings, bot)
    dp.update.middleware(ServicesMiddleware(container))
    register_routers(dp)

    await initialize_database(container.session_factory)
    await sync_configured_dates(container.session_factory)

    logger.info("Bot polling started")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
        logger.info("Bot stopped")


def run() -> None:
    settings = get_settings()
    asyncio.run(start_bot(settings))
