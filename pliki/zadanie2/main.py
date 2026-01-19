def main():
    lista_slow = ["apple", "banana", "cherry"]
    nazwa_pliku = "fruits.txt"

    with open(nazwa_pliku, "w") as plik:
        for slowo in lista_slow:
            plik.write(slowo + "\n")
    
    print("Dane zostaly zapisane do pliku")

if __name__ == "__main__":
    main()