#===========================================
# Quiz Game
# language : Python
#===========================================
import sys

# Ctrl-D (end of input) makes input() raise EOFError,
# so we catch it and close the program nicely instead of crashing
def get_input(prompt):
    try:
        return input(prompt)
    except EOFError:
        print("\nExiting the quiz game.")
        sys.exit()

while True:
    questions = [
    "What keyword is used to create a function in Python?",
    "Which function displays output?",
    "Which symbol is used for comments?",
    "What data type stores True or False?",
    "Which loop repeats while a condition is true?"
     ]


    # each question has a list of answers that are accepted
    answers = [
    ["def"],
    ["print"],
    ["#"],
    ["bool", "boolean"],
    ["while"]
    ]

    print("\n===========================")
    print("       Quiz Game")
    print("===========================")

    print("1. Start Quiz")
    print("2. Exit")

    choice = get_input("Enter your choice: ")

    if choice == '1':
        score = 0
        for i in range(len(questions)):
            print(f"\nQuestion {i + 1}: {questions[i]}")
            user_answer = get_input("Your answer: ").strip().lower()
            if user_answer in answers[i]:
                print("Correct!")
                score += 1
            else:
                print(f"Wrong! The correct answer is: {answers[i][0]}")

        print(f"\nYour final score is: {score}/{len(questions)}")

    elif choice == '2':
        print("Exiting the quiz game.")
        break

    else:
        print("Invalid choice. Please try again.")
