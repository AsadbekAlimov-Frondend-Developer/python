import asyncio
from aiogram import Dispatcher, Bot, html
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.types import Message, BotCommand
from aiogram.filters import CommandStart, Command
from tg_bot_calc_funksions import (bot_toxtaganda,bot_ishga_tushganda,start_bosganda,kalkulyator)

dp = Dispatcher()
TOKEN = "8246591511:AAG9Tm6dX05jVc6DIfQL6WWzI0RTBnWDMSA"

async def main():
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp.startup.register(bot_ishga_tushganda)
    dp.shutdown.register(bot_toxtaganda)
    dp.message.register(start_bosganda, CommandStart())
    dp.message.register(kalkulyator)
    await bot.set_my_commands([
        BotCommand(command='start', description="Botni ishga tushirish..."),
    ])

    await dp.start_polling(bot)

asyncio.run(main())
