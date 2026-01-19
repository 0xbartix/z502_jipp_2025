def main():
    filmy = {
        "Finding Nemo": [5, 2],
        "Moana": [6, 3],
        "Batman": [18, 5],
        "The Lion King": [10, 4]
    }

    while True:
        wybor = input("Podaj tytuł filmu: ").strip().title()

        if wybor in filmy:
            wiek = int(input("Ile masz lat? "))
            limit_wieku = filmy[wybor][0]
            liczba_biletów = filmy[wybor][1]

            if wiek >= limit_wieku:
                if liczba_biletów > 0:
                    print("Bilet kupiony pomyślnie!")
                    filmy[wybor][1] -= 1
                else:
                    print("Przepraszamy, brak wolnych miejsc.")
            else:
                print("Jesteś za młody na ten film.")
        else:
            print("Nie mamy tego filmu w bazie.")

if __name__ == "__main__":
    main()