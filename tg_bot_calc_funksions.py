from aiogram import Bot
from aiogram.types import Message

async def kalkulyator(message: Message):
    try:
        result = eval(message.text)
        await message.answer(result)
    except Exception as e:
        await message.answer("To'gri yozinge 🤷‍♂️")

async def bot_ishga_tushganda(bot: Bot):
    await bot.send_message(text="Bot ishga tushdi", chat_id=7467814898)

async def bot_toxtaganda(bot: Bot):
    await bot.send_message(text="Bot ishdan to‘xtadi", chat_id=7467814898)

async def start_bosganda(message: Message):
    await message.answer(f"Assalomu alaykum {message.from_user.full_name}!")

