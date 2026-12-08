from aiogram.utils.keyboard import ReplyKeyboardBuilder
from aiogram.types import KeyboardButtonRequestUsers, KeyboardButtonRequestChat
def snov_tugma():
    b = ReplyKeyboardBuilder()
    b.button(
        text="users",
        request_users=KeyboardButtonRequestUsers(
            request_id=1,
            user_is_bot=False,
            max_quantity=3,
            request_name=True,
            request_username=True,
            request_photo=True,
        )
    )
    b.button(
        text="botman",
        request_users=KeyboardButtonRequestUsers(
            request_id=2,
            user_is_bot=True,
            max_quantity=5,
            request_name=True,
            request_username=True,
            request_photo=True,
        )
    )
    b.button(
        text="kanal",
        request_chat=KeyboardButtonRequestChat(
            request_id=345,
            chat_is_channel=True,
            request_title=True,
            request_username=True,
            request_photo=True
        )
    )
    b.button(
        text="gurpa",
        request_chat=KeyboardButtonRequestChat(
            request_id=4,
            chat_is_channel=False,
            request_title=True,
            request_username=True,
            request_photo=True,
        )
    )
    b.adjust(3)
    return b.as_markup(resize_keyboard=True)
