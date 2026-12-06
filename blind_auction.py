print("Welcome to the Blind Auction Program!")

name = input("What is your name?: ")
bid = int(input("What is your bid?: $"))

dictionary = {}
dictionary[name] = bid

question = input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()

more_bidding = True

if question == "yes":
    while more_bidding:
        print("\n" * 50)  # Clear the screen for the next bidder
        name = input("What is your name?: ")
        bid = int(input("What is your bid?: $"))
        dictionary[name] = bid
        question = input("Are there any other bidders? Type 'yes' or 'no'.\n").lower()        
        if question == "no":
            more_bidding = False

# Find the highest bidder
def highest_bidder(dictionary):
    highest_bid = 0
    winner = ""
    for bidder in dictionary:
        bid_amount = dictionary[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    return winner, highest_bid

winner, highest_bid = highest_bidder(dictionary)
print(f"The winner is {winner} with a bid of ${highest_bid}.")