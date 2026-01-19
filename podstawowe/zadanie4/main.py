import random as r

def main():
    questions = ["Why is the sky blue?\n","Why is the sun round?\n","Where are all the dinosaurs?\n"]
    answer = ""
    while answer != "to wszystko!":
        answer = str(input(r.choice(questions)))

if __name__ == "__main__":
    main()