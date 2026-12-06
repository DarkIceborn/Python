import random

cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]

def deal_card():
    """This function will deal a random card from the deck."""
    card = random.choice(cards)
    return card

def calculate_score(cards):
    """This function calculates score from cards in hand."""
    if sum(cards) == 21 and len(cards) == 2: # This means a blackjack
        return 0 # Zero represents a blackjack in this case
    if 11 in cards and sum(cards) > 21: # This means that if the user has an 11 (Ace) and the sum is over 21, we want to convert the Ace to a 1 instead of an 11.
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def compare(user_score, computer_score):
    if user_score == computer_score:
        return "Draw"
    elif computer_score == 0:
        return "Lose, opponent has Blackjack"
    elif user_score == 0:
        return "Win with a Blackjack"
    elif user_score > 21:
        return "You went over. You lose"
    elif computer_score > 21:
        return "Opponent went over. You win"
    elif user_score > computer_score:
        return "You win"
    else:
        return "You lose"

def play_game():

    user_cards = []
    computer_cards = []
    is_game_over = False
    user_score = -1
    computer_score = -1

    for x in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    while not is_game_over: # For the User
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"Your cards: {user_cards}, current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_should_deal = input("Type 'y' to get another card, type 'n' to pass: ")
            if user_should_deal == "y":
                user_cards.append(deal_card())
            else:
                is_game_over = True

    while computer_score != 0 and computer_score < 17: # For the Computer
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    print(f"Your final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
    print(compare(user_score, computer_score))

while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ") == "y":
    play_game()

