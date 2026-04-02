from dataclasses import dataclass
from datetime import date, datetime


@dataclass(slots=True)
class AvailableDateDTO:
    id: int
    date: date
    available_slots: int


@dataclass(slots=True)
class BookingPreviewDTO:
    date_id: int
    date: date
    time_slot: str


@dataclass(slots=True)
class BookingCreatedDTO:
    booking_id: int
    user_id: int
    date_id: int
    date: date
    time_slot: str
    created_at: datetime


@dataclass(slots=True)
class UserBookingDTO:
    booking_id: int
    date: date
    time_slot: str
    created_at: datetime
