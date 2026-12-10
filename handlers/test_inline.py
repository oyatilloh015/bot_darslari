from aiogram import F, Router, filters, types
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from keyboards.glass_inline import avlod_inline, corai_inline, noutbuk_inline
rt = Router()
class NoutbukForm(StatesGroup):
    brand = State()
    gen = State()
    core = State()
@rt.message(filters.Command("noutbuk"))
async def noutbuk_command(msg: types.Message, state: FSMContext) -> None:
    await state.clear()
    await state.set_state(NoutbukForm.brand)
    await msg.answer("Noutbuk brendini tanlang:", reply_markup=noutbuk_inline())
@rt.callback_query(NoutbukForm.brand, F.data.startswith("noutbuk:"))
async def noutbuk_handler(callback: types.CallbackQuery, state: FSMContext) -> None:
    brand = callback.data.split(":", maxsplit=1)[1]
    await state.update_data(brand=brand.upper())
    await state.set_state(NoutbukForm.gen)

    await callback.answer(f"{brand.upper()} tanlandi")
    if callback.message:
        await callback.message.edit_text(
            f"Brend: \n{brand.upper()}\n\nQanaqa avlod xohlaysiz?",
            reply_markup=avlod_inline(),
        )


@rt.callback_query(NoutbukForm.gen, F.data.startswith("avlod:"))
async def avlod_handler(callback: types.CallbackQuery, state: FSMContext) -> None:
    gen = callback.data.split(":", maxsplit=1)[1]
    await state.update_data(gen=gen.capitalize())
    await state.set_state(NoutbukForm.core)

    await callback.answer(f"{gen.capitalize()} avlod tanlandi")
    if callback.message:
        data = await state.get_data()
        await callback.message.edit_text(
            f"Brend: \n{data['brand']} \n"
            f"Avlod: \n{gen.capitalize()} \n"
            "Endi protsessor turini tanlang:",
            reply_markup=corai_inline(),
        )


@rt.callback_query(NoutbukForm.core, F.data.startswith("corai:"))
async def corai_handler(callback: types.CallbackQuery, state: FSMContext) -> None:
    core = callback.data.split(":", maxsplit=1)[1]
    data = await state.get_data()
    await state.clear()

    await callback.answer(f"Core i{core} tanlandi")
    if callback.message:
        await callback.message.edit_text(
            "\nTanlovingiz tayyor:\n"
            f"• Brend: \n{data['brand']}\n"
            f"• Avlod: \n{data['gen']}\n"
            f"• Protsessor: Core i{core}\n"
            "Mazza qilib ishlating Mijoz!\n"
            "bizni talaganingiz uchun raxmat\n"
        )