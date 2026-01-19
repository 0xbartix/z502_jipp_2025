import os

def main():
    nazwa_pliku = "numbers.txt"
    suma_liczb = 0

    if os.path.exists(nazwa_pliku):
        with open(nazwa_pliku, "r") as plik:
            for linia in plik:
                wartosc = linia.strip()
                if wartosc:
                    suma_liczb += int(wartosc)
        
        print(f"Suma liczb: {suma_liczb}")
    else:
        print("Plik nie istnieje")

if __name__ == "__main__":
    main()