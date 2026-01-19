def main():
    imie = input("Podaj imie: ")
    wiek = input("Podaj wiek: ")
    nazwa_pliku = "user.txt"

    with open(nazwa_pliku, "w") as plik:
        plik.write(f"Imie: {imie}\n")
        plik.write(f"Wiek: {wiek}\n")

    print("Dane zostaly zapisane do pliku user.txt")

if __name__ == "__main__":
    main()