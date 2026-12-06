import random

stages = [
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========
"""
]

word_list = [
    "apple", "banana", "kiwi", "orange",
    "pear", "strawberry", "watermelon"
]
chosen_word = random.choice(word_list)

placeholder = "" # It shows how many letters the word is made of. It is only shown at the start of the game and later on, its role is replaced by "display".
word_length = len(chosen_word)

for position in range(word_length):
    placeholder += "_"

print(placeholder)

game_over = False
correct_letters = []
lives = 6

print(stages[lives])

while not game_over:
    guess = input("Guess a letter: ").lower()

    if guess in chosen_word:
        print("Right")

        if guess not in correct_letters:
            correct_letters.append(guess)
    else:
        print("Wrong")
        lives -= 1

    display = ""

    for letter in chosen_word:
        if letter in correct_letters:
            display += letter
        else:
            display += "_"

    print(display)
    print(f"Lives remaining: {lives}")
    print(stages[lives])

    if "_" not in display:
        game_over = True
        print("You win!")
    elif lives == 0:
        game_over = True
        print("You lose!")
        print(f"The word was: {chosen_word}")