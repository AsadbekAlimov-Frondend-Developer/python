import asyncio
from aiogram import Bot, Dispatcher, html
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.types import Message
from aiogram.filters import CommandStart
from myfunk import (start_bos, bot_tox, bot_ish,get_bugungi_sana, get_OyinBoshlashVaqti, get_oyingTuri,get_Oyin_joyi, get_Ishtrokchilar_soni, get_Jamoa_nomi,get_Kirish_bepulmi, get_Oyindan_keyyin_atirfand,get_Oyinda_musiqa_buladimi, get_Qoshimcha_izoh)
from mystates import MyInfo

TOKEN = "8246948251:AAG3Mj4OJcn4C2e683_RQ668vEhsP_HoQ9w"

dp = Dispatcher()

async def main():
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    dp.startup.register(bot_ish)
    dp.shutdown.register(bot_tox)

    dp.message.register(start_bos, CommandStart())
    dp.message.register(get_bugungi_sana, MyInfo.bugungi_sana)
    dp.message.register(get_OyinBoshlashVaqti, MyInfo.OyinBoshlashVaqti)
    dp.message.register(get_oyingTuri, MyInfo.oyingTuri)
    dp.message.register(get_Oyin_joyi, MyInfo.Oyin_joyi)
    dp.message.register(get_Ishtrokchilar_soni, MyInfo.Ishtrokchilar_soni)
    dp.message.register(get_Jamoa_nomi, MyInfo.Jamoa_nomi)
    dp.message.register(get_Kirish_bepulmi, MyInfo.Kirish_bepulmi)
    dp.message.register(get_Oyindan_keyyin_atirfand, MyInfo.Oyindan_keyyin_atirfand)
    dp.message.register(get_Oyinda_musiqa_buladimi, MyInfo.Oyinda_musiqa_buladimi)
    dp.message.register(get_Qoshimcha_izoh, MyInfo.Qoshimcha_izoh)

    await dp.start_polling(bot)

asyncio.run(main())
                                                                                                                                                                                                                                                                                                                                                                                                                                            