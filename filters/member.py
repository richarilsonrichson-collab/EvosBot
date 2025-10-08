from aiogram import Bot
from data.config import GROUP


async def get_chat_member(bot: Bot, user_id: int):
    member = await bot.get_chat_member(chat_id=GROUP, user_id=user_id)
    return member.status in ["administrator", "creator", "member"]