import random

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()

if difficulty == "easy":
    attempts = 10
elif difficulty == "hard":
    attempts = 5
else:
    print("Invalid difficulty. Easy mode selected.")
    attempts = 10

secret_number = random.randint(1, 100)


def check_answer(guess, secret_number):
    if guess > secret_number:
        print("Too high.")
    elif guess < secret_number:
        print("Too low.")
    else:
        print(f"You got it! The answer was {secret_number}.")


should_continue = True

while should_continue:

    print(f"You have {attempts} attempts remaining to guess the number.")

    guess = int(input("Make a guess: "))
    check_answer(guess, secret_number)

    attempts -= 1

    if guess == secret_number:
        should_continue = False
    elif attempts == 0:
        print(f"You've run out of guesses. The answer was {secret_number}.")
        should_continue = False








