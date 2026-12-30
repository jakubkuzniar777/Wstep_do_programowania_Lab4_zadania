import random

liczby = list(range(1, 50))
wylosowane = random.sample(liczby, 6)

print("Wylosowane kule:", wylosowane)
print("Posortowane:", sorted(wylosowane))
