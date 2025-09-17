import asyncio
from aiogram import Bot, Dispatcher, html
from aiogram.types import Message
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart

dp = Dispatcher()

TOKEN = '8206682902:AAHQAIPLo_Zl062hqvWMn34LSCFBhhoCf-4'

async def bot_ishga_tushganda(bot: Bot):
    await bot.send_message(chat_id=7467814898,text='bot ishlayapti')
async def bot_toxtaganda(bot: Bot):
    await bot.send_message(chat_id=7467814898,text='bot toxtadi')


async def start_bosganda(message: Message):
    await message.answer(f"""
ismingiz {html.bold(message.from_user.first_name)}
username ingiz @{html.code(message.from_user.username)}
premium misiz ? {html.code(message.from_user.is_premium)}
""")

async def main():
    dp.startup.register(bot_ishga_tushganda)
    dp.shutdown.register(bot_toxtaganda)

    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp.message.register(start_bosganda,CommandStart)
    await dp.start_polling(bot)

asyncio.run(main())