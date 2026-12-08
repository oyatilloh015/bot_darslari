from datetime import datetime
import logging
import random

from aiogram import Bot, F, Router, filters, types
from aiogram.fsm.context import FSMContext
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from config.settings import PROVIDER_TOKEN
from keyboards.car_reply import (
    BACK_TEXT,
    CANCEL_TEXT,
    arzon_name,
    car_arzon_name,
    car_color,
    car_ortacha_name,
    car_price,
    car_qimmat_name,
    car_speed,
    car_tur,
    car_year,
    color,
    ortacha,
    qimmat_name,
    tur,
)
from statess.car_state import CarState

logger = logging.getLogger(__name__)
rt = Router()

CAR_PHOTOS = [
    "https://images.unsplash.com/photo-1494976388531-d1058494cdd8?w=800",
    "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=800",
    "https://images.unsplash.com/photo-1552519507-da3b142c6e3d?w=800",
    "https://share.google/DasaUZK1z1X8xGqHThttps://share.google/DasaUZK1z1X8xGqHT"
]


def _format_number(value: int) -> str:
    return f"{value:,}".replace(",", " ")


def _allowed_names_for_tur(selected_tur: str | None) -> list[str]:
    if selected_tur == "Qimmat":
        return qimmat_name
    if selected_tur == "O'rtacha":
        return ortacha
    return arzon_name


def _name_keyboard_for_tur(selected_tur: str | None) -> types.ReplyKeyboardMarkup:
    if selected_tur == "Qimmat":
        return car_qimmat_name()
    if selected_tur == "O'rtacha":
        return car_ortacha_name()
    return car_arzon_name()


def _confirm_restart_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Tasdiqlash va to'lash",
                    callback_data="car_confirm_pay",
                )
            ],
            [
                InlineKeyboardButton(
                    text="🔄 Qayta boshlash",
                    callback_data="car_restart",
                )
            ],
        ]
    )


def _format_car_summary(data: dict) -> str:
    price_formatted = _format_number(int(data.get("car_price", 0)))
    return (
        "Ma'lumotlar tayyor! Tekshirib tasdiqlang:\n\n"
        f"• Turi: {data.get('car_tur')}\n"
        f"• Nomi: {data.get('car_name')}\n"
        f"• Rangi: {data.get('car_color')}\n"
        f"• Narxi: {price_formatted} UZS\n"
        f"• Yili: {data.get('car_year')}\n"
        f"• Tezligi: {data.get('car_speed')} km/soat"
    )


async def _parse_positive_int(
    msg: types.Message,
    min_val: int,
    max_val: int,
    error_text: str,
    reply_markup: types.ReplyKeyboardMarkup,
) -> int | None:
    raw = (msg.text or "").strip().replace(" ", "").replace(",", "")
    if not raw.isdigit():
        await msg.answer(error_text, reply_markup=reply_markup)
        return None
    val = int(raw)
    if not (min_val <= val <= max_val):
        await msg.answer(error_text, reply_markup=reply_markup)
        return None
    return val


@rt.message(filters.Command("cancel"))
@rt.message(CarState(), F.text == CANCEL_TEXT)
async def cancel_car_flow(msg: types.Message, state: FSMContext) -> None:
    current_state = await state.get_state()
    if current_state is None:
        await msg.answer(
            "Hozir faol jarayon yo'q.",
            reply_markup=types.ReplyKeyboardRemove(),
        )
        return

    await state.clear()
    await msg.answer(
        "Mashina tanlash jarayoni bekor qilindi.",
        reply_markup=types.ReplyKeyboardRemove(),
    )


@rt.message(filters.CommandStart())
@rt.message(filters.Command("car"))
async def car_command(msg: types.Message, state: FSMContext) -> None:
    await state.clear()
    await msg.answer("Mashina xarid qilish uchun bizni tanlaganingizdan xursandmiz!")
    await msg.answer("Mashina turini tanlang:", reply_markup=car_tur())
    await state.set_state(CarState.car_tur)


@rt.message(CarState.car_tur)
async def tur_hand(msg: types.Message, state: FSMContext) -> None:
    if not msg.text or msg.text not in tur:
        await msg.answer(
            "Bunday tur mavjud emas. Tugmalardan birini tanlang:",
            reply_markup=car_tur(),
        )
        return

    await state.update_data(car_tur=msg.text)
    await state.set_state(CarState.car_name)

    prompts = {
        "Qimmat": "Qimmat mashina nomini tanlang:",
        "O'rtacha": "O'rtacha narxdagi mashinani tanlang:",
    }
    prompt_text = prompts.get(msg.text, "Arzon mashinalardan birini tanlang:")
    await msg.answer(prompt_text, reply_markup=_name_keyboard_for_tur(msg.text))


@rt.message(CarState.car_name)
async def name_hand(msg: types.Message, state: FSMContext) -> None:
    data = await state.get_data()
    selected_tur = data.get("car_tur")
    keyboard = _name_keyboard_for_tur(selected_tur)

    if msg.text == BACK_TEXT:
        await state.set_state(CarState.car_tur)
        await msg.answer("Mashina turini tanlang:", reply_markup=car_tur())
        return

    allowed_names = _allowed_names_for_tur(selected_tur)
    if not msg.text or msg.text not in allowed_names:
        await msg.answer(
            "Noto‘g‘ri mashina tanlandi. Tugmalardan birini tanlang:",
            reply_markup=keyboard,
        )
        return

    await state.update_data(car_name=msg.text)
    await state.set_state(CarState.car_color)
    await msg.answer("Rang tanlang:", reply_markup=car_color())


@rt.message(CarState.car_color)
async def color_hand(msg: types.Message, state: FSMContext) -> None:
    if msg.text == BACK_TEXT:
        data = await state.get_data()
        selected_tur = data.get("car_tur")
        await state.set_state(CarState.car_name)
        await msg.answer(
            "Mashina nomini tanlang:",
            reply_markup=_name_keyboard_for_tur(selected_tur),
        )
        return

    if not msg.text or msg.text not in color:
        await msg.answer(
            "Bunday rang mavjud emas. Tugmalardan birini tanlang:",
            reply_markup=car_color(),
        )
        return

    await state.update_data(car_color=msg.text)
    await state.set_state(CarState.car_price)
    await msg.answer(
        "Mashina narxini tanlang yoki kiriting:",
        reply_markup=car_price(),
    )


@rt.message(CarState.car_price)
async def price_hand(msg: types.Message, state: FSMContext) -> None:
    if msg.text == BACK_TEXT:
        await state.set_state(CarState.car_color)
        await msg.answer("Rang tanlang:", reply_markup=car_color())
        return

    parsed_price = await _parse_positive_int(
        msg=msg,
        min_val=1,
        max_val=100_000_000_000,
        error_text="Narx 0 dan katta butun son bo‘lishi kerak. Tugmadan tanlang yoki raqam kiriting:",
        reply_markup=car_price(),
    )
    if parsed_price is None:
        return

    await state.update_data(car_price=parsed_price)
    await state.set_state(CarState.car_year)
    await msg.answer(
        "Ishlab chiqarilgan yilini tanlang yoki kiriting:",
        reply_markup=car_year(),
    )


@rt.message(CarState.car_year)
async def year_hand(msg: types.Message, state: FSMContext) -> None:
    if msg.text == BACK_TEXT:
        await state.set_state(CarState.car_price)
        await msg.answer(
            "Mashina narxini tanlang yoki kiriting:",
            reply_markup=car_price(),
        )
        return

    max_year = datetime.now().year + 1
    parsed_year = await _parse_positive_int(
        msg=msg,
        min_val=1900,
        max_val=max_year,
        error_text=f"Yil 1900 va {max_year} oralig‘ida bo‘lishi kerak. Tugmadan tanlang yoki kiriting:",
        reply_markup=car_year(),
    )
    if parsed_year is None:
        return

    await state.update_data(car_year=parsed_year)
    await state.set_state(CarState.car_speed)
    await msg.answer(
        "Maksimal tezligini tanlang yoki kiriting (km/soat):",
        reply_markup=car_speed(),
    )


@rt.message(CarState.car_speed)
async def speed_hand(msg: types.Message, state: FSMContext) -> None:
    if msg.text == BACK_TEXT:
        await state.set_state(CarState.car_year)
        await msg.answer(
            "Ishlab chiqarilgan yilini tanlang yoki kiriting:",
            reply_markup=car_year(),
        )
        return

    parsed_speed = await _parse_positive_int(
        msg=msg,
        min_val=1,
        max_val=500,
        error_text="Tezlik 1 dan 500 gacha butun son bo‘lishi kerak. Tugmadan tanlang yoki kiriting:",
        reply_markup=car_speed(),
    )
    if parsed_speed is None:
        return

    await state.update_data(car_speed=parsed_speed)
    data = await state.get_data()
    summary_text = _format_car_summary(data)

    # Reply keyboard ni yopamiz, lekin state ni saqlab turamiz (tasdiqlash yoki qayta boshlash uchun)
    await msg.answer("Jarayon yakunlandi.", reply_markup=types.ReplyKeyboardRemove())

    photo_url = random.choice(CAR_PHOTOS)
    try:
        await msg.answer_photo(
            photo=photo_url,
            caption=summary_text,
            reply_markup=_confirm_restart_keyboard(),
        )
    except Exception as exc:
        logger.warning("Failed to send car photo %s: %s", photo_url, exc)
        await msg.answer(
            summary_text,
            reply_markup=_confirm_restart_keyboard(),
        )


@rt.callback_query(F.data == "car_restart")
async def restart_car_flow(cb: types.CallbackQuery, state: FSMContext) -> None:
    await cb.answer()
    await state.clear()
    await state.set_state(CarState.car_tur)
    if cb.message:
        await cb.message.answer(
            "Jarayon qayta boshlandi. Mashina turini tanlang:",
            reply_markup=car_tur(),
        )


@rt.callback_query(F.data == "car_confirm_pay")
async def confirm_and_pay_car(cb: types.CallbackQuery, state: FSMContext, bot: Bot) -> None:
    data = await state.get_data()
    if not data or not data.get("car_name") or not data.get("car_price"):
        await cb.answer("Ma'lumotlar topilmadi. Qaytadan boshlang.", show_alert=True)
        await state.clear()
        return

    if not PROVIDER_TOKEN:
        await cb.answer("To'lov provayderi sozlanmagan.", show_alert=True)
        return

    await cb.answer()
    await state.clear()

    if not cb.message:
        return

    car_title = f"{data.get('car_name')} ({data.get('car_color')}, {data.get('car_year')})"
    car_desc = f"Turi: {data.get('car_tur')} | Max tezlik: {data.get('car_speed')} km/soat"
    amount_tiyin = int(data["car_price"]) * 100

    prices = [
        types.LabeledPrice(
            label=car_title[:32],
            amount=amount_tiyin,
        )
    ]

    await bot.send_invoice(
        chat_id=cb.message.chat.id,
        title=car_title[:32],
        description=car_desc[:255],
        payload=f"car:{data.get('car_name')}:{int(data['car_price'])}",
        provider_token=PROVIDER_TOKEN,
        currency="UZS",
        prices=prices,
    )