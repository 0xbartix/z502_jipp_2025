def main():
    vowels = 0
    consonants = 0
    text = "Programowanie Pythona"
    text = text.replace(" ", "")
    text = text.lower()

    for i in text:
        if i in ["a", "e", "y", "u", "i", "o"]:
            vowels += 1
        else:
            consonants += 1
    print(f"samogloski: {vowels}, spolgloski: {consonants}")

if __name__ == "__main__":
    main()