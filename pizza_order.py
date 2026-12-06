"""
Small pizza: $15
Medium pizza: $20
Large pizza: $25

Add pepperoni for an extra $2 for small pizza and $3 for medium or large pizza.
Add extra cheese for an extra $1 for any size pizza.
"""

print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M, or L: ").upper()
pepperoni = input("Do you want pepperoni? Y or N: ").upper()
extra_cheese = input("Do you want extra cheese? Y or N: ").upper()

bill = 0

if size == "S":
    bill += 15       
elif size == "M":
    bill += 20       
elif size == "L":
    bill += 25
else:
    print("Invalid size selected. Please choose S, M, or L.")
    exit()
   
if pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3

if extra_cheese == "Y":
    bill += 1

print(f"Your final bill is: ${bill}")