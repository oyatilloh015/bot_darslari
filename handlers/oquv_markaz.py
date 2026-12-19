from pathlib import Path
from aiogram import Router, types, filters, Bot, F
from aiogram.fsm.context import FSMContext
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardRemove,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    CopyTextButton,
    FSInputFile,
)
from statess.kurs_state import KursAnketaState
from config.settings import ADMINS

rt = Router()
BASE_DIR = Path(__file__).resolve().parent.parent
IMAGES_DIR = BASE_DIR / "images"
MARKAZ_TEL = "+998901234567"
def rasm_topish() -> Path | None:
    for nom in ("alfargoni.jpg", "alfargoni.jpeg", "alfargoni.png", "alfargoni.webp"):
        yol = IMAGES_DIR / nom
        if yol.exists():
            return yol
    return None
kurslar_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="📐 Matematika", callback_data="kurs_Matematika"),
            InlineKeyboardButton(text="📖 Ona-tili", callback_data="kurs_Ona-tili"),
        ],
        [
            InlineKeyboardButton(text="🇹🇷 Turk-tili", callback_data="kurs_Turk-tili"),
            InlineKeyboardButton(text="🇩🇪 Nems-tili", callback_data="kurs_Nems-tili"),
        ],
        [
            InlineKeyboardButton(text="🇨🇳 Xtoy-tili", callback_data="kurs_Xtoy-tili"),
        ],
    ]
)
telefon_inline_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="📋 Markaz raqamini nusxalash",
                copy_text=CopyTextButton(text=MARKAZ_TEL),
            )
        ],
        [
            InlineKeyboardButton(
                text="📱 Mening raqamimni yuborish",
                callback_data="send_my_phone",
            )
        ],
    ]
)
telefon_reply_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📞 Raqamni yuborish", request_contact=True)]
    ],
    resize_keyboard=True,
    one_time_keyboard=True,
)
@rt.message(filters.Command("start"))
async def kurs_boshlash(msg: types.Message, state: FSMContext):
    await state.clear()
    rasm_yol = rasm_topish()
    if rasm_yol:
        try:
            await msg.answer_photo(photo=FSInputFile(rasm_yol))
        except Exception as e:
            print(f"Rasmni yuborishda xatolik ({rasm_yol}): {e}")
    else:
        print(f"DIQQAT: '{IMAGES_DIR}' papkasida alfargoni rasmi topilmadi!")

    await msg.answer(
        "AL-FARG'ONI o'quv markaziga xush kelibsiz! Ma'lumotlaringizni kiriting:\n\n"
        "Ism va familiyangizni kiriting:",
        reply_markup=ReplyKeyboardRemove(),
    )
    await state.set_state(KursAnketaState.ism_familiya)


@rt.message(KursAnketaState.ism_familiya)
async def ism_olish(msg: types.Message, state: FSMContext):
    if not msg.text or not msg.text.strip():
        await msg.answer("Iltimos, ism va familiyangizni matn ko'rinishida kiriting:")
        return

    await state.update_data(ism_familiya=msg.text.strip())
    await msg.answer(
        "Qaysi kursga yozilmoqchisiz? Quyidagi shaffof tugmalardan birini tanlang:",
        reply_markup=kurslar_kb,
    )
    await state.set_state(KursAnketaState.kurs_nomi)


@rt.callback_query(KursAnketaState.kurs_nomi, F.data.startswith("kurs_"))
async def kurs_tugma_olish(call: types.CallbackQuery, state: FSMContext):
    tanlangan_kurs = call.data.removeprefix("kurs_")
    await state.update_data(kurs_nomi=tanlangan_kurs)

    await call.message.edit_text(
        f"✅ Tanlangan kurs: <b>{tanlangan_kurs}</b>",
        parse_mode="HTML",
    )
    await call.answer()

    await call.message.answer(
        "Bog'lanish uchun telefon raqamingizni yuboring (pastdagi «📞 Raqamni yuborish» tugmasini bosing yoki raqamni yozing, masalan: 998901234567):",
        reply_markup=telefon_reply_kb,
    )
    await call.message.answer(
        "Qo'shimcha shaffof tugmalar:",
        reply_markup=telefon_inline_kb,
    )
    await state.set_state(KursAnketaState.telefon_raqam)


@rt.message(KursAnketaState.kurs_nomi)
async def kurs_matn_ogohlantirish(msg: types.Message):
    await msg.answer(
        "Iltimos, yuqoridagi shaffof tugmalardan birini bosing:",
        reply_markup=kurslar_kb,
    )


@rt.callback_query(KursAnketaState.telefon_raqam, F.data == "send_my_phone")
async def inline_telefon_sorash(call: types.CallbackQuery):
    await call.answer("Pastdagi «📞 Raqamni yuborish» tugmasini bosing")
    await call.message.answer(
        "Raqamingizni yuborish uchun pastdagi «📞 Raqamni yuborish» tugmasini bosing yoki raqamni yozib yuboring:",
        reply_markup=telefon_reply_kb,
    )


@rt.message(KursAnketaState.telefon_raqam)
async def telefon_olish(msg: types.Message, state: FSMContext):
    data = await state.get_data()
    if msg.contact and msg.contact.phone_number:
        raqam = "".join(ch for ch in msg.contact.phone_number if ch.isdigit())
        await state.update_data(telefon_raqam=raqam)
        await msg.answer(
            "Yashash manzilingizni kiriting (tuman / shahar):",
            reply_markup=ReplyKeyboardRemove(),
        )
        await state.set_state(KursAnketaState.manzili)
        return
    if not msg.text:
        await msg.answer(
            "Iltimos, «📞 Raqamni yuborish» tugmasini bosing yoki raqamni faqat raqamlar bilan kiriting:",
            reply_markup=telefon_reply_kb,
        )
        return

    matn = msg.text.strip()
    if data.get("kurs_nomi", "").lower() == "matematika" and matn == "2026":
        await state.update_data(promo_kod="2026")
        await msg.answer(
            "Tabriklaymiz! Siz Matematika kursi uchun 2026 maxsus chegirmasini qo'lga kiritdingiz!\n"
            "Endi yashash manzilingizni kiriting (tuman / shahar):",
            reply_markup=ReplyKeyboardRemove(),
        )
        await state.set_state(KursAnketaState.manzili)
        return

    if matn.isdigit() and len(matn) >= 9:
        await state.update_data(telefon_raqam=matn)
        await msg.answer(
            "Yashash manzilingizni kiriting (tuman / shahar):",
            reply_markup=ReplyKeyboardRemove(),
        )
        await state.set_state(KursAnketaState.manzili)
    else:
        await msg.answer(
            "Iltimos, «📞 Raqamni yuborish» tugmasini bosing yoki telefon raqamingizni faqat raqamlar bilan (kamida 9 ta raqam) kiriting:",
            reply_markup=telefon_reply_kb,
        )


@rt.message(KursAnketaState.manzili)
async def manzil_olish(msg: types.Message, state: FSMContext, bot: Bot):
    if not msg.text or not msg.text.strip():
        await msg.answer("Iltimos, yashash manzilingizni matn ko'rinishida kiriting:")
        return

    await state.update_data(manzili=msg.text.strip())
    data = await state.get_data()
    await state.clear()

    is_matematika_2026 = (
        data.get("kurs_nomi", "").lower() == "matematika" and data.get("promo_kod") == "2026"
    )

    xabar = (
        "🎓 <b>AL-FARG'ONI — Yangi o'quvchi ro'yxatdan o'tdi!</b>\n\n"
        f"👤 Ism-familiya: {data['ism_familiya']}\n"
        f"📚 Tanlangan kurs: {data['kurs_nomi']}\n"
    )
    if "telefon_raqam" in data:
        xabar += f"📞 Telefon raqam: +{data['telefon_raqam']}\n"
    if is_matematika_2026:
        xabar += "🎟 Promo-kod: <b>2026 (Matematika maxsus chegirma)</b>\n"
    xabar += (
        f"📍 Manzil: {data['manzili']}\n"
        f"🔗 Telegram: @{msg.from_user.username or 'Mavjud emas'}"
    )

    if is_matematika_2026:
        await msg.answer(
            "Tabriklaymiz! Siz Matematika kursi uchun 2026 maxsus chegirmasini qo'lga kiritdingiz va arizangiz yuborildi.\n"
            "Batafsil ma'lumot: https://t.me/sizning_oquv_markazingiz",
            reply_markup=ReplyKeyboardRemove(),
        )
    else:
        await msg.answer(
            "Barcha ma'lumotlaringiz AL-FARG'ONI o'quv markazi adminlariga yuborildi. Tez orada siz bilan bog'lanamiz!",
            reply_markup=ReplyKeyboardRemove(),
        )

    for admin in ADMINS:
        try:
            await bot.send_message(
                chat_id=admin,
                text=xabar,
                parse_mode="HTML",
            )
        except Exception as e:
            print(f"Adminga yuborishda xatolik ({admin}): {e}")
