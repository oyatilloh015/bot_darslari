from aiogram import types,filters,Router,F
rt = Router()
@rt.inline_query(F.query == "game")
async def game_handler(inline: types.InlineQuery):
    results: list[types.InlineQueryResultUnion] = [
        types.InlineQueryResultGame(
            id="game_1",
            game_short_name="my_game_short_name",
        )
    ]

    await inline.answer(
        results=results,
        button=types.InlineQueryResultsButton(
            text="Botni ochish",
            start_parameter="from_inline_game",
        ),
        cache_time=1,
        is_personal=True,
    )
