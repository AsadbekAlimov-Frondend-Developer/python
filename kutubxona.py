
adminlar = {}
kitoblar = []
userlar = {'login':{'balance':100000, 'parol':'1212', 'xaridlar':[]}}



def kitob_qoshish():
    id = input("Kitobning ID-sini kiriting: ")
    nomi = input("Kitob nomini kiriting: ")
    author = input("Kitob authorini kiriting: ")
    narxi = int(input("Kitob narxini kiriting: "))
    kitob = {
        'id':id,
        'nomi':nomi,
        'author':author,
        'narxi':narxi
    }
    kitoblar.append(kitob)
    print("Kitob muvaffaqiyatli qo'shildi ✅")
    sorov = input("Yana kitob qo'shishni xoxlaysizmi?: ")
    if sorov=='ha':
        kitob_qoshish()
    else:
        admin_menu()


def kitob_tahrirlash():
    id = input("Tahrirlamoqchi bo`lgan kitobingizning ID-sini kiriting: ")
    for kitob in kitoblar:
        if kitob['id'] == id:
            print(f"{kitob['id']}  |  {kitob['nomi']}  |  {kitob['author']}  |  {kitob['narxi']}")
            kitob['id'] = input("O'zgartirmoqchi bo`lgan ID-ni kiriting:") or kitob['id']
            kitob['nomi'] = input("O'zgartirmoqchi bo`lgan nomni kiriting: ") or kitob['nomi']
            kitob['author'] = input("O'zgartirmoqchi bo`lgan authorni kiriting: ") or kitob['author']
            kitob['narxi'] = int(input("O'zgartirmoqchi bo`lgan narxni kiriting:"))
            print("Kitob muvaffaqiyatli yangilandi ✅")
    print("Bunday ID-li kitob mavjud emas!")
    admin_menu()


def kitob_ochirish():
    id = input("O'chirmoqchi bo`lgan kitobingizning ID-sini kiriting: ")
    for kitob in kitoblar:
        if kitob['id'] == id:
            print(f"{kitob['id']}  |  {kitob['nomi']}  |  {kitob['author']}  |  {kitob['narxi']}")
            sorov = input("Rostdan ham shu kitobni o`chirmoqchimisiz[ha/yoq]?: ")
            if sorov=='ha':
                kitoblar.remove(kitob)
                print("Kitob muvaffaqiyatli o'chirildi ✅")
                admin_menu()
            else:
                print("Kitob o`chirilmadi!")
                admin_menu()
    print("Bunday ID-li kitob mavjud emas!")
    admin_menu()


def kitob_detail():
    id = input("Ko'rmoqchi bo`lgan kitobingizning ID-sini kiriting: ")
    for kitob in kitoblar:
        if kitob['id'] == id:
            print(f"{kitob['id']}  |  {kitob['nomi']}  |  {kitob['author']}  |  {kitob['narxi']}")
    admin_menu()

def kitoblar_royhati():
    if kitoblar:
        print("KITOBLAR RO'YHATI")
        for kitob in kitoblar:
            print(f"{kitob['id']}  |  {kitob['nomi']}  |  {kitob['author']}  |  {kitob['narxi']}")

    else:
        print("Hech qanday kitob mavjud emas!")


def kitob_search():
    nomi = input("Izlamoqchi bo`lgan kitobingizning nomini kiriting: ")
    bormi = False
    for kitob in kitoblar:
        if nomi in kitob['nomi']:
            bormi = True
            print(f"{kitob['id']}  |  {kitob['nomi']}  |  {kitob['author']}  |  {kitob['narxi']}")

    if not bormi:
        print("Bunday kitob topilmadi!🚫")





def admin_menu():
    print("""
1.Kitob qo'shish
2.Kitob tahrirlash
3.Kitob o'chirish
4.Kitob detail
5.Kitoblar ro'yhati
6.Kitob search
7.Orqaga""")
    tanlov = int(input("Tanlovni kiriting: "))
    if tanlov==1:
        kitob_qoshish()
    elif tanlov==2:
        kitob_tahrirlash()
    elif tanlov==3:
        kitob_ochirish()
    elif tanlov==4:
        kitob_detail()
    elif tanlov==5:
        kitoblar_royhati()
        admin_menu()
    elif tanlov==6:
        kitob_search()
        admin_menu()
    elif tanlov==7:
        asosiy_menyu()


def admin_registration():
    new_login = input("Yangi loginni kiriting: ")
    new_parol = input("Yangi parolni kiriting: ")
    adminlar.setdefault(new_login, new_parol)
    print("Siz muvaffaqiyatli ro'yhatdan o`tdingiz!")
    asosiy_menyu()

def admin_panel():
    login = input("Loginni kiriting: ")
    parol = input("Parolni kiriting: ")
    if login in adminlar:
        if adminlar[login] == parol:
            print("Bunday admin topildi")
            admin_menu()
    else:
        print("Bunday admin topilmadi!")
        admin_registration()


def user_registration():
    new_login = input("Yangi loginni kiriting: ")
    new_parol = input("Yangi parolni kiriting: ")
    userlar[new_login] = {'parol':new_parol, 'balance':100000, 'xaridlar':[]}
    print("Siz ro'yhatdan muvaffaqiyatli o`tdingiz!")
    asosiy_menyu()

def kitob_detail_va_sotib_olish(login):
    id = input("Sotib olmoqchi bo`lgan kitobingizning ID-sini kiriting: ")
    for kitob in kitoblar:
        if kitob['id'] == id:
            print(f"{kitob['id']}  |  {kitob['nomi']}  |  {kitob['author']}  |  {kitob['narxi']}")
            sorov = input("Rostdan ham shu kitobni sotib olmoqchimisiz[ha/yoq]?: ")
            if sorov=='ha':
                if userlar[login]['balance'] >= kitob['narxi']:
                    userlar[login]['balance'] -= kitob['narxi']
                    userlar[login]['xaridlar'].append(kitob)
                    kitoblar.remove(kitob)
                    print("Siz kitobni muvaffaqiyatli sotib oldingiz!")
                    user_menu(login)
                else:
                    print(f"Siz kitobni sotib olishingiz uchun {kitob['narxi'] - userlar[login]['balance']} so'm yetmay qoldi!")
                    user_menu(login)
            else:
                print("O'yin qilma bolaaaaaaa!")
                user_menu(login)
    print("Bunday ID-li kitob mavjud emas!")
    user_menu(login)




def user_menu(login):
    print("""
1.Kitoblar ro'yhati
2.Kitob search
3.Kitob detail va sotib olish
4.Balans
5.Xaridlar
6.Orqaga""")
    tanlov = int(input("Tanlovni kiriting: "))
    if tanlov==1:
        kitoblar_royhati()
        user_menu(login)
    elif tanlov==2:
        kitob_search()
        user_menu(login)
    elif tanlov==3:
        kitob_detail_va_sotib_olish(login)
    elif tanlov==4:
        print(f"Sizning hisobingizdagi balance: {userlar[login]['balance']} so'm")
        user_menu(login)
    elif tanlov==5:
        if userlar[login]['xaridlar']:
            print("SIZNING HARIDLARINGIZ!")
            for kitob in userlar[login]['xaridlar']:
                print(f"{kitob['id']}  |  {kitob['nomi']}  |  {kitob['author']}  |  {kitob['narxi']}")
            user_menu(login)
        else:
            print("Sizda hech qanday xaridlar yo'q!")
            user_menu(login)
    elif tanlov==6:
        asosiy_menyu()


def user_panel():
    login = input("Loginni kiriting: ")
    parol = input("Parolni kiriting: ")
    if login in userlar:
        if userlar[login]['parol'] == parol:
            print("Bunday user topildi")
            user_menu(login)
    else:
        print("Bunday user topilmadi!")
        user_registration()



def asosiy_menyu():
    print("""
1.Admin panel
2.User panel
3.Dasturdan chiqish""")
    tanlov = int(input("Tanlang: "))
    if tanlov==1:
        admin_panel()
    elif tanlov==2:
        user_panel()
    elif tanlov==3:
        print("Siz dasturdan chiqdingiz!")
        exit()

asosiy_menyu()
