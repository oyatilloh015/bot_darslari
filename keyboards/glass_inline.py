from aiogram.types import (
    CopyTextButton,
    InlineKeyboardMarkup,
    SwitchInlineQueryChosenChat,
)
from aiogram.utils.keyboard import InlineKeyboardBuilder


def test_inline() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    builder.button(text="oddiy", callback_data="salom")
    builder.button(text="cobalt", callback_data="mashina")
    builder.button(text="youtube", url="https://www.youtube.com/")
    builder.button(text="ulashish", switch_inline_query="nima gap")
    builder.button(
        text="google",
        switch_inline_query_chosen_chat=SwitchInlineQueryChosenChat(
            query="qanday siz",
            allow_user_chats=True,
            allow_group_chats=True,
            allow_bot_chats=True,
            allow_channel_chats=True,
        ),
    )
    builder.button(
        text="card",
        copy_text=CopyTextButton(text="assalomu alaykum"),
    )

    builder.adjust(3)
    return builder.as_markup()