import asyncio
from aiogram import Bot,Dispatcher,html
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.types import Message
from aiogram.filters import CommandStart

TOKEN = '8246948251:AAG3Mj4OJcn4C2e683_RQ668vEhsP_HoQ9w'

dp = Dispatcher()

async def Bot_ishga_tushganda(bot:Bot):
    await bot.send_message(chat_id=7467814898,text='salom')

async def main():
    dp.startup.register(Bot_ishga_tushganda)

    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    await dp.start_polling(bot)

asyncio.run(main())
