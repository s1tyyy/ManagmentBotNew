import logging

from aiogram import Bot

from app.schemas.booking import BookingCreatedDTO


class NotificationService:
    def __init__(self, *, bot: Bot, admin_id: int) -> None:
        self.bot = bot
        self.admin_id = admin_id
        self.logger = logging.getLogger(__name__)

    async def notify_admin_about_booking(self, booking: BookingCreatedDTO) -> None:
        message = (
            "New booking created!\n"
            f"User ID: {booking.user_id}\n"
            f"Date: {booking.date.isoformat()}\n"
            f"Time: {booking.time_slot}"
        )
        try:
            await self.bot.send_message(self.admin_id, message)
        except Exception:
            self.logger.exception("Failed to notify admin about booking %s", booking.booking_id)
