def main():
    name = input("What is your name?: ")
    age = input("How old are you?: ")
    city = input("Where do you live?: ")
    interest = input("What do you like?: ")
    output = f"Hi {name}, you are {age} years old. You live in {city} and you love {interest}!"

    print(output)

if __name__ == "__main__":
    main()