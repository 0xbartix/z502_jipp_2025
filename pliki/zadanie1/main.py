import os

def main():
    nazwa_pliku = "data.txt"
    if os.path.exists(nazwa_pliku):
        print("Plik już istnieje")
    else:
        with open(nazwa_pliku, "w") as plik:
            plik.write("Przykladowe dane poczatkowe\n")
        print("Plik utworzony i dane zapisane")

if __name__ == "__main__":
    main()