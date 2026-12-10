from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

noutbuklar = [
    "asus", "msi", "acer", "lenovo", "surface",
    "huawei", "hp", "mypro", "corex",
]
avlod = [
    "9th", "10th", "11th", "12th", "13th", "ultra"
]
corai = [
    "5", "7", "9"
]
def noutbuk_inline() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for i in noutbuklar:
        builder.button(text=i.upper(), callback_data=f"noutbuk:{i}")
    builder.adjust(3)
    return builder.as_markup()
def avlod_inline() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for i in avlod:
        builder.button(
            text=i.capitalize(),
            callback_data=f"avlod:{i}")
    builder.adjust(3)
    return builder.as_markup()
def corai_inline() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for i in corai:
        builder.button(
            text=f"Core i{i}",
            callback_data=f"corai:{i}")
    builder.adjust(3)
    return builder.as_markup()