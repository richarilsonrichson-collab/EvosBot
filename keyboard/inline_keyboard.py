from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def checked_menu():
    button = InlineKeyboardButton(text="Guruhga obuna bo'lish", url="https://t.me/testp112")
    button2 = InlineKeyboardButton(text="Tekshirish ✅", callback_data="tekshirish")
    ikm = InlineKeyboardMarkup(
        inline_keyboard=[
            [button],
            [button2]
        ]
    )
    return ikm

