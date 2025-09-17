import asyncio
from aiogram import Bot, Dispatcher, html
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.types import Message, BotCommand
from tg_funksiyalar import (
    bot_ishga_tushganda,
    bot_toxtaganda,
    start_bosilganda,
    help_bosilganda,
    about_me
)
from aiogram.filters import CommandStart, Command

dp = Dispatcher()
TOKEN = "8281032567:AAFNLkC5YHYd-9QxsIEfnZ-lrR2nHWqy-C4"

async def main():
    dp.startup.register(bot_ishga_tushganda)
    dp.shutdown.register(bot_toxtaganda)  # () emas!
    dp.message.register(start_bosilganda, CommandStart())
    dp.message.register(help_bosilganda, Command('help'))
    dp.message.register(about_me, Command('about_me'))

    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    await bot.set_my_commands([
        BotCommand(command='start', description='Botni ishga tushirish'),
        BotCommand(command='help', description='Yordam'),
        BotCommand(command='about_me', description='Siz haqingizda maʼlumot beradi')
    ])

    await dp.start_polling(bot)

asyncio.run(main())
