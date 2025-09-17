from aiogram.fsm.state import State, StatesGroup

class MyInfo(StatesGroup):
    bugungi_sana = State()
    OyinBoshlashVaqti = State()
    oyingTuri = State()
    Oyin_joyi = State()
    Ishtrokchilar_soni = State()
    Jamoa_nomi = State()
    Kirish_bepulmi = State()
    Oyindan_keyyin_atirfand = State()
    Oyinda_musiqa_buladimi = State()
    Qoshimcha_izoh = State()
