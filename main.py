import asyncio, logging
from aiogram import Bot, Dispatcher

from config.settings import token




dp = Dispatcher()
async def main() :
    bot = Bot(token)

    await dp.start_polling(bot)

if __name__ == "__main__":

    try:
        logging.basicConfig(level=logging.INFO)
        asyncio.run(main())
    except KeyboardInterrupt:
        print("dasturni to'xtatdingiz!")