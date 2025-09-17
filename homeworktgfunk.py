from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from homeworktgstates import ArizaState

async def bot_ish(bot):
    await bot.send_message(chat_id=7467814898, text="Bot ishga tushdi")

async def bot_tox(bot):
    await bot.send_message(chat_id=7467814898, text="Bot to‘xtadi")

async def start_bos(message: Message, state: FSMContext):
    await message.answer(f"Assalom alaykum {message.from_user.full_name} \nUstozShogird kanalining rasmiy botiga xush kelibsiz!")
    await message.answer("Ism, familiyangizni kiriting?")
    await state.set_state(ArizaState.ism)

async def ism_qabul(message: Message, state: FSMContext):
    await state.update_data(ism=message.text)
    await message.answer("""
    🕑 Yosh: 

Yoshingizni kiriting?
Masalan, 19
    """)
    await state.set_state(ArizaState.yosh)

async def yosh_qabul(message: Message, state: FSMContext):
    await state.update_data(yosh=message.text)
    await message.answer("""
    📚 Texnologiya:

Talab qilinadigan texnologiyalarni kiriting?
Texnologiya nomlarini vergul bilan ajrating. Masalan, 

Java, C++, C#
    """)
    await state.set_state(ArizaState.texnologiya)

async def texnologiya_qabul(message: Message, state: FSMContext):
    await state.update_data(texnologiya=message.text)
    await message.answer("""
    📞 Aloqa: 

Bog`lanish uchun raqamingizni kiriting?
Masalan, +998 90 123 45 67
    """)
    await state.set_state(ArizaState.aloqa)

async def aloqa_qabul(message: Message, state: FSMContext):
    await state.update_data(aloqa=message.text)
    await message.answer("""
    🌐 Hudud: 

Qaysi hududdansiz?
Viloyat nomi, Toshkent shahar yoki Respublikani kiriting.""")
    await state.set_state(ArizaState.hudud)

async def hudud_qabul(message: Message, state: FSMContext):
    await state.update_data(hudud=message.text)
    await message.answer("""
    💰 Narxi:

Tolov qilasizmi yoki Tekinmi?
Kerak bo`lsa, Summani kiriting?
    """)
    await state.set_state(ArizaState.narx)

async def narx_qabul(message: Message, state: FSMContext):
    await state.update_data(narx=message.text)
    await message.answer("""
    👨🏻‍💻 Kasbi: 

Ishlaysizmi yoki o`qiysizmi?
Masalan, Talaba
    """)
    await state.set_state(ArizaState.kasb)

async def kasb_qabul(message: Message, state: FSMContext):
    await state.update_data(kasb=message.text)
    await message.answer("""
    🕰 Murojaat qilish vaqti: 

Qaysi vaqtda murojaat qilish mumkin?
Masalan, 9:00 - 18:00
    """)
    await state.set_state(ArizaState.vaqt)

async def vaqt_qabul(message: Message, state: FSMContext):
    await state.update_data(vaqt=message.text)
    await message.answer("""
    🔎 Maqsad: 

Maqsadingizni qisqacha yozib bering.
    """)
    await state.set_state(ArizaState.maqsad)

async def maqsad_qabul(message: Message, state: FSMContext):
    await state.update_data(maqsad=message.text)
    data = await state.get_data()

    matn = f"""
👨‍💼 Xodim:  {data['ism']}
 🕑 Yosh: 1 {data['yosh']}
 📚 Texnologiya:  {data['texnologiya']}
 🇺🇿 Telegram: @{message.from_user.username}
📞 Aloqa: {data['aloqa']}
🌐 Hudud: {data['hudud']}
💰 Narxi: {data['narx']}
👨🏻‍💻 Kasbi:  {data['kasb']}
🕰 Murojaat qilish vaqti: {data['vaqt']}
🔎 Maqsad: {data['maqsad']}
"""

    await message.answer(matn)
    await state.clear()
