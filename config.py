import asyncio

from aiogram import Bot, Dispatcher
from aiogram.enums import  ParseMode
from aiogram.client.default import DefaultBotProperties
from config_funksions import bot_ishga_tushganda , bot_ishdan_toxtanda,start_bosganda,wikipedia
from aiogram.filters import CommandStart

dp = Dispatcher()
TOKEN = "8415671567:AAGZ2HOG6WvhQs7L_dfgFVeqqzIw6oqLr4Y"
async def main():
    dp.startup.register(bot_ishga_tushganda)
    dp.message.register(start_bosganda, CommandStart())
    dp.message.register(wikipedia)
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp.shutdown.register(bot_ishdan_toxtanda)
    await dp.start_polling(bot)

asyncio.run(main())


