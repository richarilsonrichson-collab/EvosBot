from aiogram import Bot, Dispatcher, types
import asyncio
from aiogram.fsm.storage.memory import MemoryStorage
from handler import setup_message_router
import logging
# from data.config import BOT_TOKEN, ADMINS

API_TOKEN = "8486971899:AAFsfs-y0UYLACH3mCCJPcZJnOOGC54nUL0"
bot = Bot(token=API_TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)
logging.basicConfig(level=logging.INFO)


async def on_start_up(dispatcher: Dispatcher):
    logging.info(msg="Bot ishga tushdi")
    await bot.send_message(chat_id="1955590965", text="Bot ishga tushdi")


async def main():
    dp.startup.register(on_start_up)

    handler_router = setup_message_router()
    dp.include_router(handler_router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
