from aiogram import types, filters, Router, F
rt = Router()
@rt.inline_query(F.query == "futbol")
async def matn_hand(inline: types.InlineQuery):
    results = [
        types.InlineQueryResultArticle(
            id="1",
            title="Sobaslay",
            input_message_content=types.InputTextMessageContent(
                message_text="https://www.youtube.com/watch?v=HC_w0xETy7g"
            ),
            description="youtubedan havola",
            url="https://www.youtube.com/watch?v=HC_w0xETy7g",
            thumbnail_url="https://www.cntraveler.com/stories/2011-12-08/famous-zoo-animals",
        )
    ]
    await inline.answer(
        results=results,
        cache_time=1,
        is_personal=True,
    )

@rt.inline_query()
async def matn_hand2(inline: types.InlineQuery):
    msg = inline.query
    results = [
        types.InlineQueryResultArticle(
            id="2",
            title="kichik harf",
            input_message_content=types.InputTextMessageContent(
                message_text=str(msg).lower()
            ),
            description="hamma harflarni kichik qiladi"
        ),
        types.InlineQueryResultArticle(
            id="3",
            title="katta harf",
            input_message_content=types.InputTextMessageContent(
                message_text=str(msg).title()
            ),
            description="hamma harflarni katta qiladi"
        ),

    ]
    await inline.answer(
        results=results,
        cache_time=1,
        is_personal=True,
    )
