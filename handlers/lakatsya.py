from aiogram import types,filters,Router,F
rt = Router()
@rt.inline_query(F.query == "aloqa")
async def contact_location_handler(inline: types.InlineQuery):
    results: list[types.InlineQueryResultUnion] = [
        types.InlineQueryResultLocation(
            id="geo_1",
            latitude=41.2995,
            longitude=69.2401,
            title="Toshkent markazi",
        ),
        types.InlineQueryResultVenue(
            id="geo_2",
            latitude=41.3111,
            longitude=69.2797,
            title="Amir Temur xiyoboni",
            address="Toshkent shahri, Markaz",
        ),
        types.InlineQueryResultContact(
            id="geo_3",
            phone_number="+998901234567",
            first_name="Ali",
            last_name="Valiyev",
        ),
    ]

    await inline.answer(
        results=results,
        cache_time=1,
        is_personal=True,
    )
