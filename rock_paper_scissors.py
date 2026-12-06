import random

rock = "🪨"
paper = "📄"
scissors = "✂️"

choices = [rock, paper, scissors]

answer = input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n")
answer = int(answer)

if answer >= 3 or answer < 0:
    print("You typed an invalid number, you lose!")
else:
    print(f"You chose {choices[answer]}")

# Computer Choice
computer_choice = random.choice(choices)
print(f"Computer chose {computer_choice}")

# Human Choice
human_choice = choices[answer]
print(f"Your choice: {human_choice}")

# Determine Winner
if human_choice == computer_choice:
    print("It's a draw!")
elif (human_choice == rock and computer_choice == scissors) or \
     (human_choice == paper and computer_choice == rock) or \
     (human_choice == scissors and computer_choice == paper):
    print("You win!")
else:
    print("You lose!")

