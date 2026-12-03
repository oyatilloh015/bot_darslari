from aiogram import types, filters, Router
from keyboards.snov_tugma import snov_tugma
rt = Router()
@rt.message(filters.Command("tugma"))
async def tugma_hand(msg: types.Message):
    await msg.answer("tanlang", reply_markup=snov_tugma())
from aiogram import types, filters, Router
from keyboards.snov_tugma import snov_tugma

rt = Router()


@rt.message(filters.Command("tugma"))
async def tugma_hand(msg: types.Message):
    await msg.answer("Tanlang", reply_markup=snov_tugma())


@rt.message()
async def user_hand(msg: types.Message):
    if msg.users_shared:
        for user in msg.users_shared.users:
            id = user.user_id
            ism = user.first_name or "Mavjud emas"
            familya = user.last_name or "Mavjud emas"
            username = f"@{user.username}" if user.username else "Mavjud emas"

            n = f"Ism: {ism}\n"
            n += f"Familya: {familya}\n"
            n += f"Username: {username}\n"
            n += f"ID: {id}\n"

            if user.photo:
                rasm = user.photo[-1].file_id
                await msg.answer_photo(photo=rasm, caption=n)
            else:
                await msg.answer(n + "\nRasm mavjud emas")
    elif msg.chat_shared:

