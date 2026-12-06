import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '=', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

# Easy Level - Order not randomised:
# e.g. 4 letter, 2 symbol, 2 number = JduE

password = "" #Initialize an empty string to store the password
for char in range(nr_letters): # This loop will run for the number of letters specified by the user
  password += random.choice(letters) # Add a random letter to the password
for char in range(nr_symbols): # This loop will run for the number of symbols specified by the user
  password += random.choice(symbols) # Add a random symbol to the password
for char in range(nr_numbers): # This loop will run for the number of numbers specified by the user
  password += random.choice(numbers) # Add a random number to the password

print(f"Your password is: {password}")

# Hard Level - Order of characters randomised:
# e.g. 4 letter, 2 symbol, 2 number = g^2jk8&P

password_list = [] # Initialize an empty list to store the characters of the password
for char in range(nr_letters): # This loop will run for the number of letters specified by the user
  password_list.append(random.choice(letters)) # Add a random letter to the password list
for char in range(nr_symbols): # This loop will run for the number of symbols specified by the user
    password_list.append(random.choice(symbols)) # Add a random symbol to the password list
for char in range(nr_numbers): # This loop will run for the number of numbers specified by the user
    password_list.append(random.choice(numbers)) # Add a random number to the password list

random.shuffle(password_list) # Shuffle the order of characters in the password list
password = "" # Initialize an empty string to store the shuffled password
for char in password_list: # This loop will run for each character in the password list
  password += char
print(f"Your shuffled password is: {password}")

