import time

sekundy = int(input("Podaj czas w sekundach: "))

for pozostalo in range(sekundy, 0, -1):
    print(f"Pozostało sekund: {pozostalo}")
    time.sleep(1)

print("Koniec czasu!")
