from database import SessionLocal, tablolari_olustur
from models import AracDB

tablolari_olustur()

db = SessionLocal()

# Model, günlük ücret, müsaitlik durumu
arac_verileri = {
    "Renault": [
        ("Clio", 1250, True),
        ("Megane", 1850, True),
        ("Captur", 2150, False),
        ("Austral", 2850, True),
        ("Taliant", 1150, True),
        ("Symbol", 950, False),
        ("Koleos", 3100, True),
        ("Fluence", 1350, True)
    ],
    "Toyota": [
        ("Yaris", 1450, True),
        ("Corolla", 2050, False),
        ("C-HR", 2650, True),
        ("RAV4", 3850, True),
        ("Auris", 1550, False),
        ("Camry", 3450, True),
        ("Hilux", 3650, True),
        ("Land Cruiser", 7500, True)
    ],
    "Fiat": [
        ("Egea", 1100, True),
        ("Panda", 850, True),
        ("500", 1300, False),
        ("500X", 1750, True),
        ("Doblo", 1650, True),
        ("Fiorino", 1050, False),
        ("Linea", 900, True),
        ("Punto", 980, True)
    ],
    "Volkswagen": [
        ("Polo", 1500, True),
        ("Golf", 2250, True),
        ("Passat", 3050, False),
        ("Tiguan", 3550, True),
        ("T-Roc", 2750, True),
        ("Taigo", 2450, False),
        ("Arteon", 4150, True),
        ("Touareg", 6850, True)
    ],
    "BMW": [
        ("118i", 2850, True),
        ("218i", 3250, False),
        ("320i", 3750, True),
        ("420i", 4450, True),
        ("520i", 4950, True),
        ("X1", 4050, False),
        ("X3", 5750, True),
        ("X5", 7800, True)
    ],
    "Mercedes": [
        ("A180", 3150, True),
        ("B180", 3350, True),
        ("C200", 4350, False),
        ("E200", 5650, True),
        ("S400", 9500, True),
        ("CLA 200", 3950, False),
        ("GLA 200", 4250, True),
        ("GLC 300", 6750, True)
    ],
    "Hyundai": [
        ("i10", 1000, True),
        ("i20", 1320, False),
        ("i30", 1720, True),
        ("Bayon", 1820, True),
        ("Kona", 2420, True),
        ("Tucson", 2920, False),
        ("Elantra", 2120, True),
        ("Santa Fe", 3920, True)
    ],
    "Honda": [
        ("Jazz", 1420, True),
        ("Civic", 2320, True),
        ("City", 1620, False),
        ("Accord", 3320, True),
        ("HR-V", 2720, True),
        ("CR-V", 3720, False),
        ("ZR-V", 3120, True),
        ("e:Ny1", 3520, True)
    ],
    "Peugeot": [
        ("108", 1020, True),
        ("208", 1520, True),
        ("308", 2220, False),
        ("408", 2820, True),
        ("508", 3420, True),
        ("2008", 2520, False),
        ("3008", 3220, True),
        ("5008", 4020, True)
    ],
    "Ford": [
        ("Fiesta", 1220, True),
        ("Focus", 1920, False),
        ("Puma", 2620, True),
        ("Kuga", 3620, True),
        ("Mondeo", 2020, True),
        ("EcoSport", 2125, False),
        ("Ranger", 4620, True),
        ("Mustang", 8200, True)
    ],
    "Audi": [
        ("A1", 2550, True),
        ("A3", 2950, True),
        ("A4", 3855, False),
        ("A5", 4650, True),
        ("A6", 5850, True),
        ("Q2", 3455, False),
        ("Q3", 4550, True),
        ("Q5", 6550, True)
    ],
    "Skoda": [
        ("Fabia", 1355, True),
        ("Scala", 1655, False),
        ("Octavia", 2355, True),
        ("Superb", 3355, True),
        ("Kamiq", 2155, True),
        ("Karoq", 2855, False),
        ("Kodiaq", 3955, True),
        ("Enyaq", 4855, True)
    ],
    "Opel": [
        ("Corsa", 1280, True),
        ("Astra", 1880, True),
        ("Insignia", 2480, False),
        ("Mokka", 2380, True),
        ("Crossland", 1980, True),
        ("Grandland", 2980, False),
        ("Combo", 1580, True),
        ("Zafira", 2780, True)
    ],
    "Citroen": [
        ("C1", 880, True),
        ("C2", 920, False),
        ("C3", 1380, True),
        ("C4", 2080, True),
        ("C5 Aircross", 3080, True),
        ("C3 Aircross", 1780, False),
        ("Berlingo", 1680, True),
        ("C4 X", 2280, True)
    ],
    "Nissan": [
        ("Micra", 1180, True),
        ("Note", 1480, True),
        ("Juke", 2180, False),
        ("Qashqai", 2880, True),
        ("X-Trail", 3880, True),
        ("Navara", 4280, False),
        ("Leaf", 2680, True),
        ("Ariya", 4780, True)
    ]
}

try:
    yeni_araclar = []

    # Mevcut marka ve model bilgilerini al
    mevcut_kayitlar = {
        (arac.marka, arac.model)
        for arac in db.query(AracDB).all()
    }

    for marka, modeller in arac_verileri.items():
        for model, fiyat, musait in modeller:

            # Aynı marka ve model varsa tekrar ekleme
            if (marka, model) in mevcut_kayitlar:
                continue

            yeni_arac = AracDB(
                marka=marka,
                model=model,
                gunluk_ucret=fiyat,
                musait=musait
            )

            yeni_araclar.append(yeni_arac)
            mevcut_kayitlar.add((marka, model))

    db.add_all(yeni_araclar)
    db.commit()

    print(f"{len(yeni_araclar)} yeni araç eklendi.")
    print(f"Toplam araç sayısı: {db.query(AracDB).count()}")

finally:
    db.close()