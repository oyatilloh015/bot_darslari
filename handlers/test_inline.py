from aiogram import F, Router, filters, types
from aiogram.exceptions import TelegramBadRequest

from keyboards.glass_inline  import test_inline

rt = Router()


async def _safe_edit_text(
    message: types.Message,
    text: str,
    reply_markup: types.InlineKeyboardMarkup | None = None,
) -> None:
    try:
        await message.edit_text(text=text, reply_markup=reply_markup)
    except TelegramBadRequest as e:
        if "message is not modified" not in str(e):
            raise


async def _safe_delete(message: types.Message) -> None:
    try:
        await message.delete()
    except TelegramBadRequest:
        pass


@rt.message(filters.Command("car"))
async def car_command(msg: types.Message) -> None:
    await msg.answer(
        "Kerakli tugmani tanlang:",
        reply_markup=test_inline(),
    )


@rt.callback_query(F.data == "ooo")
async def ooo_callback(callback: types.CallbackQuery) -> None:
    await callback.answer("Prastoy tugmani bosibsiz-da", show_alert=True)
    if isinstance(callback.message, types.Message):
        await _safe_edit_text(
            callback.message,
            "Oddiy tugma bosildi. Yana bir tugmani tanlang:",
            reply_markup=test_inline(),
        )


@rt.callback_query(F.data == "mashina")
async def mashina_callback(callback: types.CallbackQuery) -> None:
    await callback.answer("Cobalt tanlandi! Mashina olgingiz kelyaptimi?", show_alert=True)
    if isinstance(callback.message, types.Message):
        await _safe_delete(callback.message)