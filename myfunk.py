from aiogram.types import Message
from aiogram import Bot
from aiogram.fsm.context import FSMContext
from mystates import MyInfo


async def bot_ish(bot: Bot):
    await bot.send_message(text='ishlayapti', chat_id=7467814898)

async def bot_tox(bot: Bot):
    await bot.send_message(text='bot toxtadi', chat_id=7467814898)


async def start_bos(message: Message, state: FSMContext):
    await message.answer('Salom!\n1 Bugungi sana: ')
    await state.set_state(MyInfo.bugungi_sana)

async def get_bugungi_sana(message: Message, state: FSMContext):
    await state.update_data(bugungi_sana=message.text)
    await message.answer('2 Oyin boshlanish vaqti: ')
    await state.set_state(MyInfo.OyinBoshlashVaqti)

async def get_OyinBoshlashVaqti(message: Message, state: FSMContext):
    await state.update_data(OyinBoshlashVaqti=message.text)
    await message.answer('3 Oyin turi: ')
    await state.set_state(MyInfo.oyingTuri)

async def get_oyingTuri(message: Message, state: FSMContext):
    await state.update_data(oyingTuri=message.text)
    await message.answer('4 Oyin joyi: ')
    await state.set_state(MyInfo.Oyin_joyi)

async def get_Oyin_joyi(message: Message, state: FSMContext):
    await state.update_data(Oyin_joyi=message.text)
    await message.answer('5 Ishtirokchilar soni: ')
    await state.set_state(MyInfo.Ishtrokchilar_soni)

async def get_Ishtrokchilar_soni(message: Message, state: FSMContext):
    await state.update_data(Ishtrokchilar_soni=message.text)
    await message.answer('6 Jamoa nomi: ')
    await state.set_state(MyInfo.Jamoa_nomi)

async def get_Jamoa_nomi(message: Message, state: FSMContext):
    await state.update_data(Jamoa_nomi=message.text)
    await message.answer('7 Kirish bepulmi? (ha yoki yoq)')
    await state.set_state(MyInfo.Kirish_bepulmi)

async def get_Kirish_bepulmi(message: Message, state: FSMContext):
    await state.update_data(Kirish_bepulmi=message.text)
    await message.answer('8 Oyindan keyin atirfand: ')
    await state.set_state(MyInfo.Oyindan_keyyin_atirfand)

async def get_Oyindan_keyyin_atirfand(message: Message, state: FSMContext):
    await state.update_data(Oyindan_keyyin_atirfand=message.text)
    await message.answer('9 Oyinda musiqa bo‘ladimi? ')
    await state.set_state(MyInfo.Oyinda_musiqa_buladimi)

async def get_Oyinda_musiqa_buladimi(message: Message, state: FSMContext):
    await state.update_data(Oyinda_musiqa_buladimi=message.text)
    await message.answer('10 Qo‘shimcha izoh: ')
    await state.set_state(MyInfo.Qoshimcha_izoh)

async def get_Qoshimcha_izoh(message: Message, state: FSMContext):
    await state.update_data(Qoshimcha_izoh=message.text)
    data = await state.get_data()

    matn = f""" Yig'ilgan ma'lumotlar:
bugungi sana: {data['bugungi_sana']}
boshlanish vaqti: {data['OyinBoshlashVaqti']}
Oyin turi: {data['oyingTuri']}
oyin joy: {data['Oyin_joyi']}
ishtirokchlar soni: {data['Ishtrokchilar_soni']}
Jamao nomi: {data['Jamoa_nomi']}
Kirish bepulmi: {data['Kirish_bepulmi']}
oyindan keyin atirfand: {data['Oyindan_keyyin_atirfand']}
oyinda musiqa boladimi: {data['Oyinda_musiqa_buladimi']}
qoshimcha izoh: {data['Qoshimcha_izoh']}
"""
    await message.answer(matn)
    await state.clear()
