#1
def kwadrat(liczba):
    return liczba**2
x = int(input("Podaj liczbę: "))
wynik = kwadrat(x)
print(f"Kwadrat liczby {x} wynosi: {wynik}")

#2
def odwroc_tekst(tekst):
    return tekst[::-1]

napis = input("Podaj tekst do odwrócenia: ")
print("Odwrócony tekst:", odwroc_tekst(napis))

#3
def powitanie(imie="Użytkowniku",jezyk="polski"):
    if jezyk == "polski":
        print(f"Cześć, {imie}.")
    elif jezyk == "angielski":
        print(f"Hello, {imie}.")
    elif jezyk == "niemiecki":
        print(f"Guten Morgen, {imie}.")
    else:
        print(f"Witaj, {imie}.")

powitanie()

powitanie("Anna")

powitanie("John", "angielski")

powitanie("Hans", "niemiecki")

powitanie("Carlos", "hiszpański")

#4
def oblicz_srednia(lista_liczb):
    if len(lista_liczb) == 0:
        return 0
    return sum(lista_liczb) / len(lista_liczb)

liczby = [4, 8, 15, 16, 23, 42]
wynik = oblicz_srednia(liczby)
print(f"Średnia z listy {liczby} wynosi: {wynik:.2f}")

#5
def oblicz_bmi(waga, wzrost):
    bmi = waga / (wzrost ** 2)
    print(f"Twoje BMI wynosi: {bmi:.2f}")

    if bmi < 18.5:
        print("Zakres: niedowaga")
    elif 18.5 <= bmi < 25:
        print("Zakres: pożądana masa ciała")
    elif 25 <= bmi < 30:
        print("Zakres: nadwaga")
    elif 30 <= bmi < 35:
        print("Zakres: otyłość I stopnia")
    elif 35 <= bmi < 40:
        print("Zakres: otyłość II stopnia")
    else:
        print("Zakres: otyłość III stopnia")

    return bmi

w = float(input("Podaj wagę w kg: "))
h = float(input("Podaj wzrost w metrach (np. 1.80): "))
oblicz_bmi(w, h)

#6
import math

def pole_trojkata(a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
          raise ValueError("Długości boków muszą być dodatnie.")
    if a + b <= c or a + c <= b or b + c <= a:
         raise ValueError("Z podanych boków nie można zbudować trójkąta.")

    s = (a + b + c) / 2
    pole = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return pole

try:
    a = float(input("Podaj bok a: "))
    b = float(input("Podaj bok b: "))
    c = float(input("Podaj bok c: "))
    print(f"Pole trójkąta wynosi: {pole_trojkata(a, b, c):.2f}")
except ValueError as e:
    print("Błąd danych:", e)

#7
def potega(a, n):
    if n < 0:
        return 1 / potega(a, -n)
    if n == 0:
        return 1
    return a * potega(a, n - 1)

a = float(input("Podaj liczbę a: "))
n = int(input("Podaj stopień potęgi n: "))
print(f"{a} do potęgi {n} wynosi: {potega(a, n)}")

#8A
def wyswietl_parametry(*args):
    for parametr in args:
        print(parametr)

wyswietl_parametry(1, 5, "tekst", 3.14, True)

#8B
def znajdz_maksimum(*args):
    if len(args) == 0:
        return None
    return max(args)

print("Maksimum:", znajdz_maksimum(4, 15, 2, 99, 23))

#9
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

n = int(input("Który wyraz ciągu Fibonacciego obliczyć (n)? "))
if n < 0:
    print("Podaj liczbę nieujemną.")
else:
    print(f"F({n}) = {fibonacci(n)}")
