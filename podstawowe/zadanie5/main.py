def dodaj(a, b):
    return a + b

def odejmij(a, b):
    return a - b

def pomnoz(a, b):
    return a * b

def podziel(a, b):
    if b == 0:
        return "Błąd: Dzielenie przez zero"
    return a / b

def main():
    print("Wybierz operację:")
    print("a. Dodawanie")
    print("b. Odejmowanie")
    print("c. Mnożenie")
    print("d. Dzielenie")

    wybor = input("Wybierz opcję (a/b/c/d): ")

    if wybor in ('a', 'b', 'c', 'd'):
        liczba1 = float(input("Podaj pierwszą liczbę: "))
        liczba2 = float(input("Podaj drugą liczbę: "))

        if wybor == 'a':
            print(f"Wynik: {dodaj(liczba1, liczba2)}")
        elif wybor == 'b':
            print(f"Wynik: {odejmij(liczba1, liczba2)}")
        elif wybor == 'c':
            print(f"Wynik: {pomnoz(liczba1, liczba2)}")
        elif wybor == 'd':
            print(f"Wynik: {podziel(liczba1, liczba2)}")
    else:
        print("Błąd: Nieprawidłowa opcja!")

if __name__ == "__main__":
    main()