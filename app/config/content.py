from calendar import monthcalendar
from datetime import date


MENU_CAPTION = "Выбери услугу"
DATES_CAPTION = "Выбери день"
TIMES_CAPTION = "Выберите время для записи"
FAQ_CAPTION = (
    "Здесь будут появляться самые"
    "часто задаваемые вопросы клиентов❓\n\n"
    "Если кратко, бот🤖\nоздан для облегчения"
    "работы мастера и помогает клиентам быстро"
    "и легко записывать и не забывать о своей записи😊"
)
PRICE_CAPTION = (
    "Маникюр без покрытия - 650₽\n"
    "Маникюр + покрытие гель лак - 1500₽\n\n"
    "Наращивание ногтей - 2000₽\n"
    "Каждые 0.5 см - 200₽\n\n"
    "Дизайн на всех ноготках\n"
    "--------------------------------------------------\n"
    "Френч - 200₽\n"
    "Втирка - 150₽"
)
REVIEWS_CAPTION = "Пока что здесь нет отзывов т.к. это демоверсия"
NO_BOOKINGS_CAPTION = "К сожалению у вас нет ближайших записей😔"
BOOKING_SUCCESS_TEMPLATE = "Вы успешно записаны {day}-ого на {time} часов"
MY_BOOKING_TEMPLATE = "У вас есть запись {day}-ого на {time}⌛️"
SUPPORT_URL = "https://t.me/jk_nowil"

MAIN_BANNER = "banner.png"
DATES_BANNER = "banner2.png"
BOOKINGS_BANNER = "banner3.png"
FAQ_BANNER = "banner4.png"
PRICE_BANNER = "banner5.png"
REVIEWS_BANNER = "banner6.png"
WORK_IMAGES = ["var1.jpg", "var2.jpg", "var3.jpg", "var4.jpg"]

LEGACY_DAY_SLOTS = {
    23: ["13:00", "17:00"],
    25: ["11:00", "13:00", "17:00"],
    26: ["13:00"],
    30: ["11:00", "17:00"],
}
WEEKDAY_HEADER = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]


def resolve_schedule_dates(today: date | None = None) -> dict[date, list[str]]:
    today = today or date.today()
    target_year = today.year
    target_month = today.month

    if max(LEGACY_DAY_SLOTS) < today.day:
        if target_month == 12:
            target_month = 1
            target_year += 1
        else:
            target_month += 1

    return {
        date(target_year, target_month, day): slots[:]
        for day, slots in LEGACY_DAY_SLOTS.items()
    }


def build_calendar_rows(available_days: dict[int, int], target_date: date | None = None) -> list[list[str]]:
    target_date = target_date or next(iter(resolve_schedule_dates().keys()))
    rows = [WEEKDAY_HEADER]
    for week in monthcalendar(target_date.year, target_date.month):
        row: list[str] = []
        for day in week:
            if day == 0:
                row.append("•")
            elif day in available_days:
                row.append(str(day))
            else:
                row.append("•")
        rows.append(row)
    rows.append(["Назад"])
    return rows
