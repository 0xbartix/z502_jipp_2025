import os

def main():
    plik_zrodlowy = "numbers.txt"
    plik_docelowy = "copy.txt"

    if os.path.exists(plik_zrodlowy):
        with open(plik_zrodlowy, "r") as zrodlo:
            zawartosc = zrodlo.read()
        
        with open(plik_docelowy, "w") as cel:
            cel.write(zawartosc)
            
        print("Plik zostal skopiowany pomyslnie")
    else:
        print("Plik zrodlowy nie istnieje")

if __name__ == "__main__":
    main()