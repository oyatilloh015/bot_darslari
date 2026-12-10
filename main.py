import asyncio, logging
from aiogram import Bot, Dispatcher

from config.settings import token



from handlers.articel import rt as articel
from handlers.photo import rt as photo
from handlers.audio import rt as audio
from handlers.lakatsya import rt as lakatsya
from handlers.game import rt as game
dp = Dispatcher()
async def main() :
    bot = Bot(token)
    dp.include_router(photo)
    dp.include_router(articel)
    dp.include_router(lakatsya)
    dp.include_router(game)
    dp.include_router(audio)
    await dp.start_polling(bot)

if __name__ == "__main__":

    try:
        logging.basicConfig(level=logging.INFO)
        asyncio.run(main())
    except KeyboardInterrupt:
        print("dasturni to'xtatdingiz!")