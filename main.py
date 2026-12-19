import asyncio, logging
from aiogram import Bot, Dispatcher

from config.settings import token
from handlers.test import rt as test
from handlers.oquv_markaz import rt as oquv_markaz
dp = Dispatcher()
async def main() :
    bot = Bot(token)
    dp.include_routers(
        test,
        oquv_markaz,
    )

    await dp.start_polling(bot)

if __name__ == "__main__":

    try:
        logging.basicConfig(level=logging.INFO)
        asyncio.run(main())
    except KeyboardInterrupt:
        print("dasturni to'xtatdingiz!")