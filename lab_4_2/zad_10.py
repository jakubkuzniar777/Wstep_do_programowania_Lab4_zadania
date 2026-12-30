import math
import random

a = int(input("Początek przedziału (liczba całkowita > 0): "))
b = int(input("Koniec przedziału: "))

if a <= 0 or b < a:
    print("Błędny przedział: wymagane 0 < początek <= koniec.")
else:
    krotka = tuple(random.randint(a, b) for _ in range(10))
    srednia = math.prod(krotka) ** (1 / len(krotka))
    print("Krotka:", krotka)
    print(f"Średnia geometryczna: {srednia:.4f}")
