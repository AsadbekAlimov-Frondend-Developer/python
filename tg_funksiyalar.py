from aiogram import Bot
from aiogram.types import Message


async def bot_ishga_tushganda(bot: Bot):
    await bot.send_message(text='Bot ishga tushdi...', chat_id=7467814898)

async def bot_toxtaganda(bot:Bot):
    await bot.send_message(chat_id=7467814898,text='bot ishdan toxtadi...')

async def start_bosilganda(message:Message):
    await message.answer("Assalomu aleykum!")

async def help_bosilganda(message:Message):
    matn = f"""
asalomu aleykum {message.from_user.full_name}
bu bot yordam bera oladi
"""
    await message.answer(matn)


async def about_me(message:Message,bot:Bot):
    user = await bot.get_chat(message.from_user.id)
    user_photo = await message.from_user.get_profile_photos()


    matn = f"{message.from_user.mention_html('Siz')} haqingizda malumot !!! \n\n"
    matn += f"ISM: {message.from_user.first_name}\n"
    matn += f"FAMILIYAngiz: {message.from_user.last_name}\n"

    if user.bio:
        matn += f"BIO: {user.bio}\n"
    if message.from_user.username:
        matn += f"USERNAME: @{message.from_user.username}"
    matn += f"\n chat id : {message.from_user.id}"
    if user_photo.photos:
        user_picture = user_photo.photos[0][-1].file_id
        await message.answer_photo(user_picture,caption=matn)
    else:
        await message.answer(matn)
