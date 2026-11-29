from aiogram import types, filters,Router
from keyboards.snov_tugma import snov_tugma
rt = Router()
@rt.message(filters.Commands('tugma'))
async def mashiq(msg: types.Message):
    await msg.answer("xohlagan tugmani tanla!",reply_markup=snov_tugma)

@rt.message()
async def tugma(msg: types.Message):
    print(msg.user_shared)
    print(msg.chat.shared)