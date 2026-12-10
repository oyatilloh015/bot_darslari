from aiogram import types,filters,Router,F
rt = Router()

@rt.inline_query(F.query == "fayl")
async def file_handler(inline: types.InlineQuery):
    results: list[types.InlineQueryResultUnion] = [
        types.InlineQueryResultAudio(
            id="file_1",
            audio_url="https://example.com/track.mp3",
            title="Audio trek",
            performer="Ijrochi nomi",
            caption="MP3 audio fayl",
        ),
        types.InlineQueryResultVoice(
            id="file_2",
            voice_url="https://example.com/voice.ogg",
            title="Ovozli xabar",
            caption="OGG voice xabar",
        ),
        types.InlineQueryResultDocument(
            id="file_3",
            document_url="https://example.com/doc.pdf",
            title="Hujjat (PDF)",
            mime_type="application/pdf",
            description="PDF faylni yuborish",
            caption="Foydali hujjat",
        ),
    ]

    await inline.answer(
        results=results,
        cache_time=1,
        is_personal=True,
    )
