from aiogram import types, Router, F
from aiogram.filters import Command
import asyncio
from filters.group_chat import IsGroup
from filters.private_chat import IsPrivate

router = Router()

list = ["ahmoq", "jinni", "odobsiz"]
@router.message(IsGroup(), F.text.func(lambda text: any(word in text.lower() for word in list)))
async def handle_insults(message: types.Message):
    result = await message.reply("Iltimos, odobli bo'ling!")
    await message.delete()
    await asyncio.sleep(3)
    await result.delete()




