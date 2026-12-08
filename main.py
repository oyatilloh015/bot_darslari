import asyncio, logging
from aiogram import Bot, Dispatcher

from config.settings import token



from handlers.chats import rt as chat
# from handlers.keraksiz import rt as keraksiz
# from handlers.referal import rt as referal
# from handlers.aniqla import rt as aniqla
# from handlers.date import rt as date
# from handlers.Users import rt as User
# from handlers.start import rt as start
# from handlers.text import rt as text
# from handlers.kompiyuterlar import rt as laptot
# from handlers.mashinalar import rt as car
# from handlers.mevalar import rt as fruit
# from handlers.ranglar import rt as color
# from handlers.info import rt as info
# from handlers.help import rt as help
# from handlers.delete import rt as delete
# from handlers.photo import rt as photo
# from handlers.forward import rt as forward
# from handlers.reply import rt as reply
from handlers.mashiq import rt as mashiq
from handlers.test import rt as test
from handlers.tolov import rt as tolov
from handlers.test_inline import rt as belgi_inline
dp = Dispatcher()
async def main() :
    bot = Bot(token)
    dp.include_router(belgi_inline)
    dp.include_router(tolov)
    dp.include_router(test)
    dp.include_router(mashiq)
    # dp.include_router(referal)
    # dp.include_router(aniqla)
    # dp.include_router(date)
    # dp.include_router(User)
    # dp.include_router(info)
    # dp.include_router(help)
    # dp.include_router(laptot)
    # dp.include_router(car)
    # dp.include_router(fruit)
    # dp.include_router(color)
    # dp.include_router(photo)
    # dp.include_router(reply)
    # dp.include_router(keraksiz)
    # dp.include_router(forward)
    # dp.include_router(start)
    # dp.include_router(delete)
    # dp.include_router(text)

    await dp.start_polling(bot)

if __name__ == "__main__":

    try:
        logging.basicConfig(level=logging.INFO)
        asyncio.run(main())
    except KeyboardInterrupt:
        print("dasturni to'xtatdingiz!")