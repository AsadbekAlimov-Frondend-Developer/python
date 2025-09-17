from aiogram import Bot
from aiogram.types import Message, ReplyKeyboardRemove
from tugmalar import asosiy_menu_tugmalari
from mystate import AdminMessageState
from aiogram.fsm.context import FSMContext



async def bot_ishga_tushganda(bot: Bot):
    await bot.send_message(chat_id=7467814898, text="Bot ishga tushdi...")

async def bot_toxtaganda(bot: Bot):
    await bot.send_message(chat_id=7467814898, text="Bot to'xtadi...")

async def start_bosganda(message: Message, state: FSMContext):
    await message.answer("Assalomu alaykum, quyidagi tugmalardan birini tanlang!", reply_markup=asosiy_menu_tugmalari)


# async def knopkalarni_yoqotish(message: Message):
#     await message.answer("So'rovingiz qabul qilindi", reply_markup=ReplyKeyboardRemove())

async def birinchi_tugma(message: Message):
    await message.answer("Birinchi tugma muvaffaqiyatli bosildi 😊", reply_markup=ReplyKeyboardRemove())

async def dollar_kursi(message: Message):
    from datetime import datetime
    vaqt = str(datetime.now())
    vaqt_clice = vaqt[:19]
    import requests
    url = 'https://v6.exchangerate-api.com/v6/4349ab33d20d7bcd8b3d14da/latest/USD'
    response = requests.get(url)
    data = response.json()
    uzb_money = data['conversion_rates']['UZS']
    text = f"Bugungi sana: {vaqt_clice}  \n1$ = {uzb_money} so'm"
    await message.answer(text)


async def send_message_to_admin(message: Message, state: FSMContext):
    await message.answer("Adminga yubormoqchi bo`lgan xabaringizni kiriting!")
    await state.set_state(AdminMessageState.message)

async def action(message: Message, state: FSMContext, bot: Bot):
    await message.answer("Xabaringiz adminga muvaffaqiyatli yuborildi✅")
    matn = f"{message.from_user.full_name}-dan xabar keldi\n\n{message.text}"
    await bot.send_message(chat_id=7467814898, text=matn)
    await state.clear()
