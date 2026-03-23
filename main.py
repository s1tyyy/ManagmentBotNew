from aiogram import Bot, Dispatcher, Router
import asyncio
from config import TOKEN
from handlers import register_routes

async def main():
    bot = Bot(token=TOKEN)
    dp = Dispatcher()
    
    register_routes(dp)
    
    await dp.start_polling(bot)
    
if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен")