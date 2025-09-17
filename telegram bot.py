import asyncio
from aiogram import Bot, Dispatcher, html
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.types import Message
from aiogram.filters import CommandStart

TOKEN = "7628772932:AAHL9JWYo0mZQOAdw7XxZu8IMBfMexp8Qfg"

dp = Dispatcher()

async def bot_ishga_tushganda(bot: Bot):
    await bot.send_message(chat_id=7467814898, text="Bot ishga tushdi...")

async def bot_toxtaganda(bot: Bot):
    await bot.send_message(chat_id=7467814898, text="Bot ishdan to'xtadi...")

async def start_bosganda(message: Message):
    await message.answer(f"Assalomu alaykum {html.code(message.from_user.first_name)} Aka ")

async def main():
    dp.startup.register(bot_ishga_tushganda)
    dp.message.register(start_bosganda, CommandStart())

    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    dp.shutdown.register(bot_toxtaganda)

    await dp.start_polling(bot)

asyncio.run(main())
