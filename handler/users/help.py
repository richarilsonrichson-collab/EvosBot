from aiogram import types, Router
from aiogram.filters import Command

router = Router()

@router.message(Command("help"))
async def start_message(message: types.Message):
    await message.answer(text="Qanday yordam bera olaman")