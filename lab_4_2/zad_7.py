from datetime import datetime

MIESIACE = ["stycznia", "lutego", "marca", "kwietnia", "maja", "czerwca",
            "lipca", "sierpnia", "września", "października", "listopada",
            "grudnia"]


def ladna_data(d):
    return f"{d.day} {MIESIACE[d.month - 1]} {d.year}"


tekst = input("Data ostatnich laboratoriów (dd.mm.rrrr): ")
laby = datetime.strptime(tekst, "%d.%m.%Y")
kolokwium = datetime(2024, 12, 17)  
teraz = datetime.now()

print("Dzisiaj:", ladna_data(teraz))
print(f"Od laboratoriów ({ladna_data(laby)}) upłynęło dni: "
      f"{(teraz.date() - laby.date()).days}")

if kolokwium > teraz:
    roznica = kolokwium - teraz
    godziny, reszta = divmod(roznica.seconds, 3600)
    print(f"Do kolokwium ({ladna_data(kolokwium)}) zostało: "
          f"{roznica.days} dni, {godziny} godz., {reszta // 60} min")
elif kolokwium.date() == teraz.date():
    print("Kolokwium jest dzisiaj!")
else:
    print(f"Kolokwium ({ladna_data(kolokwium)}) już było, "
          f"dni temu: {(teraz.date() - kolokwium.date()).days}")
