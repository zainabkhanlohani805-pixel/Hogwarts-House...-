
print("***😊!WELCOME TO HOGWARTS!😊***")
def welcome():
    name = input("What's your name? ")
    print("\nHello", name, "!let's find your hogwarts house.")
    return name

def sorting_hat():
    score = [0, 0, 0, 0]
    houses = ["Gryffindor", "Ravenclaw", "Hufflepuff", "Slythrn"]
    questions = [
        ("what describes you best?", ["brave", "smart", "loyal", "ambitious"]),
        ("choose a subject:", ["defence", "potions", "herbology", "history"]),
        ("what matters most?", ["success", "knowledge", "friendship", "power"])
    ]

    for question, options in questions:
        print("\n" + question)
        for i, option in enumerate(options, 1):
            print(i, option)

        while True:
            try:
                answer = int(input("Choose 1, 2, 3 or 4: "))
                if 1 <= answer <= 4:
                    score[answer - 1] += 1
                    break
                else:
                    print("invalid choice! brooo try again.")
            except ValueError:
                print("invalid input! enter a number.")

    result = score.index(max(score))
    return houses[result]

def show_result(name, house):
    print("\ntHE SORTING HAT HAS DECIDED!")
    print(name, "belongs to", house + "!")
    print("welcome to your new hogwarts family!")

student = welcome()
house = sorting_hat()
show_result(student, house)
