import os

def main():
    plik_wejsciowy = "raw.txt"
    plik_wyjsciowy = "clean.txt"

    if os.path.exists(plik_wejsciowy):
        with open(plik_wejsciowy, "r") as zrodlo:
            linie = zrodlo.readlines()

        niepuste_linie = []
        for linia in linie:
            if linia.strip() != "":
                niepuste_linie.append(linia)

        with open(plik_wyjsciowy, "w") as cel:
            cel.writelines(niepuste_linie)
            
        print("Puste linie zostaly usuniete, wynik zapisano w clean.txt")
    else:
        print("Plik raw.txt nie istnieje")

if __name__ == "__main__":
    main()