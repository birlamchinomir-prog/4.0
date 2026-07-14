avtomobillar = {
    "Chevrolet Cobalt": {"kunlik_narx": 200000, "band": False},
    "Chevrolet Nexia": {"kunlik_narx": 180000, "band": False},
    "Hyundai Sonata": {"kunlik_narx": 350000, "band": False},
    "Toyota Camry": {"kunlik_narx": 500000, "band": False},
    "Lacetti": {"kunlik_narx": 220000, "band": False}
}

ijaralar = {}


def bosh_menu():
    print()
    print("=== AVTOMOBIL IJARASI ===")
    print("1. Mavjud avtomobillarni ko'rish")
    print("2. Avtomobil ijaraga olish")
    print("3. Avtomobilni qaytarish")
    print("4. Barcha ijaralarni ko'rish")
    print("5. Umumiy daromadni hisoblash")
    print("6. Eng arzon avtomobilni topish")
    print("7. Narx oralig'i bo'yicha qidirish")
    print("8. Chiqish")
    print()


def mavjud_avtomobillar():
    print("=== Mavjud avtomobillar ===")
    topildi = False
    for nomi in avtomobillar:
        if not avtomobillar[nomi]["band"]:
            print(f"{nomi}: {avtomobillar[nomi]['kunlik_narx']} so'm/kun")
            topildi = True
    if not topildi:
        print("Hozircha mavjud avtomobil yo'q")


def avtomobil_ijaraga_olish():
    nomi = input("Ijaraga olmoqchi bo'lgan avtomobil nomini kiriting: ")
    if nomi not in avtomobillar:
        print("Bunday avtomobil mavjud emas")
        return
    if avtomobillar[nomi]["band"]:
        print("Bu avtomobil band")
        return

    mijoz_ismi = input("Mijoz ismini kiriting: ")
    kunlar_soni = int(input("Necha kunga ijaraga olasiz: "))

    avtomobillar[nomi]["band"] = True
    jami_narx = avtomobillar[nomi]["kunlik_narx"] * kunlar_soni

    depozit = jami_narx * 0.2

    ijaralar[nomi] = {
        "mijoz": mijoz_ismi,
        "kunlar": kunlar_soni,
        "jami_narx": jami_narx,
        "depozit": depozit
    }

    print(f"{nomi} {mijoz_ismi} ga ijaraga berildi")
    print(f"Jami to'lov: {jami_narx} so'm")
    print(f"Depozit (20%): {round(depozit, 2)} so'm")


def avtomobilni_qaytarish():
    nomi = input("Qaytarilayotgan avtomobil nomini kiriting: ")
    if nomi not in ijaralar:
        print("Bu avtomobil uchun ijara topilmadi")
        return
    avtomobillar[nomi]["band"] = False
    del ijaralar[nomi]
    print(f"{nomi} qaytarildi")


def barcha_ijaralar():
    if len(ijaralar) == 0:
        print("Hozircha ijaralar yo'q")
        return
    print("=== Barcha faol ijaralar ===")
    for nomi in ijaralar:
        malumot = ijaralar[nomi]
        print(f"{nomi}: {malumot['mijoz']}, {malumot['kunlar']} kun, {malumot['jami_narx']} so'm")


def umumiy_daromad():
    if len(ijaralar) == 0:
        print("Hozircha ijaralar yo'q")
        return
    jami = 0
    for nomi in ijaralar:
        jami += ijaralar[nomi]["jami_narx"]
    print(f"Umumiy daromad: {jami} so'm")


def eng_arzon_avtomobil():
    eng_arzon_nomi = None
    eng_past_narx = float("inf")
    for nomi in avtomobillar:
        if avtomobillar[nomi]["kunlik_narx"] < eng_past_narx:
            eng_past_narx = avtomobillar[nomi]["kunlik_narx"]
            eng_arzon_nomi = nomi
    print(f"Eng arzon avtomobil: {eng_arzon_nomi} ({eng_past_narx} so'm/kun)")


def narx_oraligi_boyicha_qidirish():
    minimal = float(input("Minimal narxni kiriting: "))
    maksimal = float(input("Maksimal narxni kiriting: "))

    topildi = False
    print(f"=== {minimal} - {maksimal} so'm oralig'idagi avtomobillar ===")
    for nomi in avtomobillar:
        narx = avtomobillar[nomi]["kunlik_narx"]
        if minimal <= narx <= maksimal:
            print(f"{nomi}: {narx} so'm/kun")
            topildi = True
    if not topildi:
        print("Bu narx oralig'ida avtomobil topilmadi")


def dastur_haqida():
    print()
    print("Bu dastur avtomobil ijarasi tizimini boshqarish uchun yaratilgan.")
    print("Avtomobil ijaraga berish, qaytarish va daromadni hisoblash mumkin.")
    print()


def asosiy_dastur():
    dastur_haqida()

    while True:
        bosh_menu()
        tanlov = input("Amalni tanlang (1-8): ")

        if tanlov == "1":
            mavjud_avtomobillar()
        elif tanlov == "2":
            avtomobil_ijaraga_olish()
        elif tanlov == "3":
            avtomobilni_qaytarish()
        elif tanlov == "4":
            barcha_ijaralar()
        elif tanlov == "5":
            umumiy_daromad()
        elif tanlov == "6":
            eng_arzon_avtomobil()
        elif tanlov == "7":
            narx_oraligi_boyicha_qidirish()
        elif tanlov == "8":
            print("Dastur yakunlandi. Xayr!")
            break
        else:
            print("Noto'g'ri tanlov, 1 dan 8 gacha son kiriting")


asosiy_dastur()