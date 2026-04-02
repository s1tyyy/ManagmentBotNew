import logging

from aiogram import Router
from aiogram.types import ErrorEvent

router = Router()
logger = logging.getLogger(__name__)


@router.error()
async def global_error_handler(event: ErrorEvent) -> bool:
    logger.exception("Unhandled bot error", exc_info=event.exception)
    if event.update.message:
        await event.update.message.answer("Something went wrong. Please try again in a moment.")
    elif event.update.callback_query:
        await event.update.callback_query.answer("Something went wrong. Please try again.", show_alert=True)
    return True
