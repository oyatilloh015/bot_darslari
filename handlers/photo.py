from aiogram import Router, F, types

rt = Router()

@rt.inline_query(F.query == "rasm")
async def media_handler(inline: types.InlineQuery):
    results: list[types.InlineQueryResultUnion] = [
        types.InlineQueryResultPhoto(
            id="media_1",
            photo_url="https://example.com/photo.jpg",
            thumbnail_url="https://example.com/photo_thumb.jpg",
            title="Rasm namunasi",
            description="URL orqali rasm yuborish",
            caption="Tanlangan rasm",
        ),
        types.InlineQueryResultVideo(
            id="media_2",
            video_url="https://example.com/video.mp4",
            mime_type="video/mp4",
            thumbnail_url="https://example.com/video_thumb.jpg",
            title="Video namunasi",
            description="MP4 video yuborish",
            caption="Tanlangan video",
        ),
        types.InlineQueryResultGif(
            id="media_3",
            gif_url="https://example.com/animation.gif",
            thumbnail_url="https://example.com/gif_thumb.jpg",
            title="GIF namunasi",
            caption="GIF animatsiya",
        ),
        types.InlineQueryResultMpeg4Gif(
            id="media_4",
            mpeg4_url="https://example.com/loop.mp4",
            thumbnail_url="https://example.com/mpeg4_thumb.jpg",
            title="MPEG4 GIF namunasi",
            caption="H.264/MP4 animatsiya",
        ),
    ]

    await inline.answer(
        results=results,
        cache_time=1,
        is_personal=True,
    )
