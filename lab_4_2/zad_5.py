import random

liczby = list(range(1, 50))          # liczby od 1 do 49
wylosowane = random.sample(liczby, 6)  # 6 różnych liczb, bez powtórzeń

print("Wylosowane kule:", wylosowane)
print("Posortowane:", sorted(wylosowane))
