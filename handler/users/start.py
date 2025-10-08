from aiogram import types, Router, F
from aiogram.filters import Command

from keyboard.default_keyboard import main_keyboard

router = Router()
evos_logo = "https://ik.imagekit.io/qve5v7bsa/photo_2025-10-07_15-35-43.jpg?updatedAt=1759833378457"


@router.message(Command("start"))
async def start_message(message: types.Message):
    await message.answer_photo(photo=evos_logo,
                               reply_markup=main_keyboard())





