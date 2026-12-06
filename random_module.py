import random
import custom_module

random_integer = random.randint(1, 100) # This line of code generates a random integer between 1 and 100, inclusive. Each time you run this code, it will produce a different random number within that range.
print(random_integer)

print(custom_module.my_favourite_number) # This line of code prints the value of the variable my_favourite_number from the custom_module.

# Creating a random float between 0 and 1
random_float = random.random() # This line of code generates a random float between 0.0 and 1. Each time you run this code, it will produce a different random float within that range.
print(random_float)

random_number_0_to_1 = random.random() * 100 # This line of code generates a random float between 0.0 and 1.0, and then multiplies it by 100 to get a random float between 0.0 and 100. Each time you run this code, it will produce a different random float within that range.
print(random_number_0_to_1)

random_float_range = random.uniform(1.5, 10.5) # This line of code generates a random float between 1.5 and 10.5, inclusive. Each time you run this code, it will produce a different random float within that range.
print(random_float_range)

# Random Heads or Tails
random_coin = random.randint(0, 1) # This line of code generates a random integer between 0 and 1, inclusive. Each time you run this code, it will produce either 0 or 1, simulating a coin flip.
if random_coin == 0:
    print("Heads")
else:
    print("Tails")