
from aiogram import types, Router, F
from aiogram.filters import Command

from keyboard.default_keyboard import main_keyboard

router = Router()
menu_logo = "https://ik.imagekit.io/qve5v7bsa/photo_2025-10-07_15-44-43.jpg?updatedAt=1759833897961"


@router.message(F.text == "Menyu")
async def start_message(message: types.Message):
    await message.answer_photo(photo=menu_logo,
                               caption="<a href='https://evos.uz/'>Evos saytiga o'tish</a>",
                               parse_mode="HTML")
    await message.answer(text="<a href='https://www.instagram.com/evosuzbekistan/'>Instagram</a> | "
                              "<a href='https://t.me/evosdeliverybot'>Telegram</a> | "
                              "<a href='https://www.facebook.com/evosuzbekistan/'>Facebook</a>",
                         parse_mode="HTML")





