import random

data = [
    {
        "name": "Cristiano Ronaldo",
        "followers": 215000000,
        "description": "Footballer",
        "country": "Portugal",
    },
    {
        "name": "LeBron James",
        "followers": 130000000,
        "description": "Basketball player",
        "country": "USA",
    },
    {
        "name": "Kylie Jenner",
        "followers": 395000000,
        "description": "Reality TV star",
        "country": "USA",
    },
    {
        "name": "Bonny Tyer",
        "followers": 1000000,
        "description": "Singer",
        "country": "UK",
    },
    {
        "name": "Taylor Swift",
        "followers": 250000000,
        "description": "Singer and songwriter",
        "country": "USA",
    },
    {
        "name": "Selena Gomez",
        "followers": 350000000,
        "description": "Singer and actress",
        "country": "USA",
    },
    {
        "name": "Dwayne Johnson",
        "followers": 300000000,
        "description": "Actor and former professional wrestler",
        "country": "USA",
    },
    {
        "name": "Miley Cyrus",
        "followers": 150000000,
        "description": "Singer and actress",
        "country": "USA",
    }
]

print("Welcome to the Higher Lower Game!")
print("You will be presented with two celebrities, and you have to guess which one has more followers on social media.")

accumulated_score = 0

for x in data:
    celebrity1 = random.choice(data)
    celebrity2 = random.choice(data)

    while celebrity1 == celebrity2:
        celebrity2 = random.choice(data)

    print(f"\nCelebrity 1: {celebrity1['name']}, {celebrity1['description']}, from {celebrity1['country']}.")
    print(f"Celebrity 2: {celebrity2['name']}, {celebrity2['description']}, from {celebrity2['country']}.")

    guess = input("Who has more followers? Type '1' for Celebrity 1 or '2' for Celebrity 2: ")

    if (guess == '1' and celebrity1['followers'] > celebrity2['followers']) or (guess == '2' and celebrity2['followers'] > celebrity1['followers']):
        print("Correct! You guessed the right celebrity.")
        accumulated_score += 1
        print(f"Your current score is: {accumulated_score}")
    else:
        print("Incorrect. Better luck next time!")

    play_again = input("Do you want to play again? (yes/no): ")
    if play_again.lower() != 'yes':
        break


