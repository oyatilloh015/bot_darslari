from aiogram.types import ReplyKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder

BACK_TEXT = "⬅️ Orqaga"
CANCEL_TEXT = "❌ Bekor qilish"

tur = ["Qimmat", "Arzon", "O'rtacha"]
qimmat_name = ["Bmw", "L9", "Mersades", "Ferari", "Bugatti", "Royisroyis"]
arzon_name = ["Jiguli", "Damas", "Cobalt", "Matiz", "Spark", "Tikko"]
ortacha = ["Kiya", "Supra", "Bivaydi", "Nexiy 2", "Trekr", "Malibu 2", "Onix"]
color = ["Qizil", "Qora", "Kok", "Oq", "Yashil", "Pushti", "Jigarang"]

price = ["5000", "10000", "15000", "25000", "50000", "80000", "100000"]
year = ["2020", "2022", "2023", "2024", "2025", "2026", "2027"]
speed = ["160", "180", "200", "220", "250", "300"]


def _build_reply_keyboard(
    items: list[str],
    row_width: int = 2,
    include_back: bool = True,
    include_cancel: bool = True,
    one_time: bool = False,
) -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    for item in items:
        builder.button(text=item)
    builder.adjust(row_width)

    nav_buttons: list[str] = []
    if include_back:
        nav_buttons.append(BACK_TEXT)
    if include_cancel:
        nav_buttons.append(CANCEL_TEXT)

    if nav_buttons:
        nav_builder = ReplyKeyboardBuilder()
        for nav_text in nav_buttons:
            nav_builder.button(text=nav_text)
        nav_builder.adjust(len(nav_buttons))
        builder.attach(nav_builder)

    return builder.as_markup(resize_keyboard=True, one_time_keyboard=one_time)


def car_tur() -> ReplyKeyboardMarkup:
    return _build_reply_keyboard(
        tur,
        row_width=2,
        include_back=False,
        include_cancel=True,
    )


def car_qimmat_name() -> ReplyKeyboardMarkup:
    return _build_reply_keyboard(qimmat_name, row_width=2)


def car_arzon_name() -> ReplyKeyboardMarkup:
    return _build_reply_keyboard(arzon_name, row_width=2)


def car_ortacha_name() -> ReplyKeyboardMarkup:
    return _build_reply_keyboard(ortacha, row_width=2)


def car_color() -> ReplyKeyboardMarkup:
    return _build_reply_keyboard(color, row_width=2)


def car_price() -> ReplyKeyboardMarkup:
    return _build_reply_keyboard(price, row_width=2, one_time=True)


def car_year() -> ReplyKeyboardMarkup:
    return _build_reply_keyboard(year, row_width=3, one_time=True)


def car_speed() -> ReplyKeyboardMarkup:
    return _build_reply_keyboard(speed, row_width=3, one_time=True)