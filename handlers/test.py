from aiogram import types, filters, Router, Bot, F
from aiogram.utils.keyboard import InlineKeyboardBuilder
from config.settings import PROVIDER_TOKEN

rt = Router()

SUBJECTS = {
    "matematika": {
        "title": "Matematika kursi (1 oy)",
        "description": "DTM va milliy sertifikat uchun maxsus tayyorlov kursi",
        "price": 300_000 * 100,
        "is_vip": False,
        "in_stock": True,
    },
    "ingliz_tili": {
        "title": "Ingliz tili / IELTS (1 oy)",
        "description": "General English va IELTS imtihoniga tayyorgarlik",
        "price": 400_000 * 100,
        "is_vip": False,
        "in_stock": True,
    },
    "python": {
        "title": "Python dasturlash (1 oy)",
        "description": "Noldan Telegram botlar va Backend yaratish kursi",
        "price": 300_000 * 100,
        "is_vip": False,
        "in_stock": True,
    },
    "fizika": {
        "title": "Fizika kursi (1 oy)",
        "description": "Nazariya, masalalar ishlash va milliy sertifikatga tayyorlov",
        "price": 300_000 * 100,
        "is_vip": False,
        "in_stock": True,
    },
    "kimyo": {
        "title": "Kimyo kursi (1 oy)",
        "description": "Organik va noorganik kimyo hamda test yechish usullari",
        "price": 300_000 * 100,
        "is_vip": False,
        "in_stock": True,
    },
    "vip_matematika": {
        "title": "VIP Matematika kursi (1 oy)",
        "description": "Mentor bilan 1-ga-1 darslar, yopiq kanal, haftalik mock test va shaxsiy tahlil",
        "base_subject": "matematika",
        "is_vip": True,
        "in_stock": True,
    },
    "vip_ingliz_tili": {
        "title": "VIP Ingliz tili / IELTS (1 oy)",
        "description": "Speaking amaliyoti, Writing tekshiruvi, yopiq resurslar va mentor nazorati",
        "base_subject": "ingliz_tili",
        "is_vip": True,
        "in_stock": True,
    },
    "vip_python": {
        "title": "VIP Python dasturlash (1 oy)",
        "description": "Code review, real loyihalar, yopiq darsliklar va ustoz bilan to'g'ridan-to'g'ri aloqa",
        "base_subject": "python",
        "is_vip": True,
        "in_stock": True,
    },
    "vip_fizika": {
        "title": "VIP Fizika kursi (1 oy)",
        "description": "Shaxsiy mentorlik, murakkab masalalar tahlili, yopiq kanal va haftalik sinovlar",
        "base_subject": "fizika",
        "is_vip": True,
        "in_stock": True,
    },
    "vip_kimyo": {
        "title": "VIP Kimyo kursi (1 oy)",
        "description": "Yakkalik maslahatlar, qo'shimcha masalalar bazasi, yopiq guruh va ustoz nazorati",
        "base_subject": "kimyo",
        "is_vip": True,
        "in_stock": True,
    },
}


def get_subject_price(subject: dict) -> int:
    if subject.get("is_vip"):
        base_id = subject.get("base_subject")
        base_subject = SUBJECTS.get(base_id)
        if base_subject:
            return base_subject["price"]
    return subject["price"]


def transparent_button(text: str, callback_data: str) -> types.InlineKeyboardButton:
    return types.InlineKeyboardButton(text=text, callback_data=callback_data)


def category_keyboard() -> types.InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(transparent_button("📘 Standart fanlar (5)", "cat:standard"))
    builder.row(transparent_button("👑 VIP fanlar (5)", "cat:vip"))
    builder.row(transparent_button("✖️ Bekor qilish", "cat:cancel"))
    return builder.as_markup()


def cancel_confirm_keyboard() -> types.InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        transparent_button("✅ Ha, bekor qilish", "cat:confirm_cancel"),
        transparent_button("↩️ Davom etish", "cat:back"),
    )
    return builder.as_markup()


def reopened_keyboard() -> types.InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(transparent_button("🔄 Kurslarni qayta ko'rish", "cat:back"))
    return builder.as_markup()


def subjects_keyboard(is_vip: bool) -> types.InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    for subject_id, info in SUBJECTS.items():
        if info["in_stock"] and info.get("is_vip") == is_vip:
            price_uzs = get_subject_price(info) // 100
            builder.row(
                transparent_button(
                    text=f"{info['title']} — {price_uzs:,} so'm",
                    callback_data=f"buy_subject:{subject_id}",
                )
            )
    builder.row(
        transparent_button("⬅️ Ortga", "cat:back"),
        transparent_button("✖️ Bekor qilish", "cat:cancel"),
    )
    return builder.as_markup()


@rt.callback_query(F.data == "noop")
async def noop_handler(call: types.CallbackQuery):
    await call.answer()


@rt.message(filters.Command("fanlar"))
async def show_categories(msg: types.Message):
    await msg.answer(
        "📚 <b>Kurs turini tanlang:</b>\n\n"
        "• <b>Standart</b> — asosiy darslar va amaliyot\n"
        "• <b>VIP</b> — shaxsiy mentor, yopiq resurslar va tahlil",
        reply_markup=category_keyboard(),
        parse_mode="HTML",
    )


@rt.callback_query(F.data.startswith("cat:"))
async def open_category(call: types.CallbackQuery):
    action = call.data.split(":")[1]

    if action == "cancel":
        await call.message.edit_text(
            "⏸ <b>Kurs tanlash jarayoni to'xtatilsinmi?</b>\n"
            "Agar tasodifan bosgan bo'lsangiz, davom ettirishingiz mumkin.",
            reply_markup=cancel_confirm_keyboard(),
            parse_mode="HTML",
        )
        await call.answer()
        return

    if action == "confirm_cancel":
        await call.message.edit_text(
            "🗑 <b>Kurs tanlash bekor qilindi.</b>\n"
            "Istalgan vaqtda pastdagi tugma yoki <code>/fanlar</code> buyrug'i orqali qayta boshlashingiz mumkin.",
            reply_markup=reopened_keyboard(),
            parse_mode="HTML",
        )
        await call.answer("Bekor qilindi")
        return

    if action == "back":
        await call.message.edit_text(
            "📚 <b>Kurs turini tanlang:</b>\n\n"
            "• <b>Standart</b> — asosiy darslar va amaliyot\n"
            "• <b>VIP</b> — shaxsiy mentor, yopiq resurslar va tahlil",
            reply_markup=category_keyboard(),
            parse_mode="HTML",
        )
        await call.answer()
        return

    is_vip = action == "vip"
    title = "👑 <b>VIP fanlar ro'yxati:</b>" if is_vip else "📘 <b>Standart fanlar ro'yxati:</b>"
    await call.message.edit_text(
        title,
        reply_markup=subjects_keyboard(is_vip=is_vip),
        parse_mode="HTML",
    )
    await call.answer()


@rt.callback_query(F.data.startswith("buy_subject:"))
async def send_subject_invoice(call: types.CallbackQuery, bot: Bot):
    subject_id = call.data.split(":")[1]
    subject = SUBJECTS.get(subject_id)

    if not subject or not subject["in_stock"]:
        await call.answer("Kechirasiz, bu fan uchun qabul yopilgan.", show_alert=True)
        return

    amount = get_subject_price(subject)
    prices = [
        types.LabeledPrice(
            label=subject["title"],
            amount=amount,
        )
    ]
    await bot.send_invoice(
        chat_id=call.message.chat.id,
        title=subject["title"],
        description=subject["description"],
        payload=subject_id,
        provider_token=PROVIDER_TOKEN,
        currency="UZS",
        prices=prices,
        need_name=True,
        need_phone_number=True,
    )
    await call.answer()


@rt.pre_checkout_query()
async def pre_hand(pre_checkout: types.PreCheckoutQuery):
    subject_id = pre_checkout.invoice_payload
    subject = SUBJECTS.get(subject_id)
    if not subject or not subject["in_stock"]:
        await pre_checkout.answer(
            ok=False,
            error_message="Kechirasiz, bu fan uchun guruhlar to'lgan yoki mavjud emas.",
        )
        return
    expected_amount = get_subject_price(subject)
    if pre_checkout.total_amount != expected_amount:
        await pre_checkout.answer(
            ok=False,
            error_message="To'lov summasi noto'g'ri. Qayta urinib ko'ring.",
        )
        return
    await pre_checkout.answer(ok=True)


@rt.message(F.successful_payment)
async def success_hand(msg: types.Message):
    payment = msg.successful_payment
    subject_id = payment.invoice_payload
    subject = SUBJECTS.get(subject_id, {})
    paid_amount = payment.total_amount // 100
    status_label = "👑 VIP Kurs" if subject.get("is_vip") else "📘 Standart Kurs"
    await msg.answer(
        f"✅ To'lov muvaffaqiyatli yakunlandi!\n\n"
        f"🏷 Turi: {status_label}\n"
        f"📚 Fan: {subject.get('title', subject_id)}\n"
        f"💰 Summa: {paid_amount:,} {payment.currency}\n"
        f"🧾 Chek ID: <code>{payment.telegram_payment_charge_id}</code>",
        parse_mode="HTML",
    )
