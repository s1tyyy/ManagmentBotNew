from aiogram import Dispatcher

from handlers.start import router as start_router
from handlers.writee import router as write_router
from handlers.my_writes import router as my_writes_router
from handlers.FAQ import router as faq_router
from handlers.works import router as works_router
from handlers.money import router as money_router
from handlers.peoples import router as people_router

def register_routes(dp: Dispatcher):
    dp.include_router(start_router)
    dp.include_router(write_router)
    dp.include_router(my_writes_router)
    dp.include_router(faq_router)
    dp.include_router(works_router)
    dp.include_router(money_router)
    dp.include_router(people_router)