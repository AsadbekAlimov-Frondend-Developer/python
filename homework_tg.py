import asyncio
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from homeworktgstates import ArizaState
from aiogram.types import Message
from aiogram.filters import CommandStart

from homeworktgfunk import (bot_ish, bot_tox, start_bos,ism_qabul, yosh_qabul, texnologiya_qabul,aloqa_qabul, hudud_qabul, narx_qabul,kasb_qabul, vaqt_qabul, maqsad_qabul)

TOKEN = "7881009648:AAFr4f6vktyLfjRUW5D4ZT_Uqdc42g1S_YM"

dp = Dispatcher()

async def main():
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    dp.startup.register(bot_ish)
    dp.shutdown.register(bot_tox)
    dp.message.register(start_bos, CommandStart())
    dp.message.register(ism_qabul, ArizaState.ism)
    dp.message.register(yosh_qabul, ArizaState.yosh)
    dp.message.register(texnologiya_qabul, ArizaState.texnologiya)
    dp.message.register(aloqa_qabul, ArizaState.aloqa)
    dp.message.register(hudud_qabul, ArizaState.hudud)
    dp.message.register(narx_qabul, ArizaState.narx)
    dp.message.register(kasb_qabul, ArizaState.kasb)
    dp.message.register(vaqt_qabul, ArizaState.vaqt)
    dp.message.register(maqsad_qabul, ArizaState.maqsad)

    await dp.start_polling(bot)

asyncio.run(main())
