# Looping Through a List
fruits = ["apple", "banana", "cherry"]
for x in fruits:
  print(x)

# Looping Through a String
for x in "banana":
  print(x)

# Looping Through a List Using Indexes
fruits = ["apple", "banana", "cherry"]
for i in range(len(fruits)):
  print(fruits[i])

# Looping Through a Dictionary
thisdict =	{
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
for x in thisdict:
  print(x)

for x in thisdict.values():
  print(x)

# Range Function
for x in range(6): # Output: 0, 1, 2, 3, 4, 5
  print(x)

for y in range(2, 6): # Output: 2, 3, 4, 5
  print(y)

for z in range(2, 30, 3): # Output: 2, 5, 8, 11, 14, 17, 20, 23, 26, 29
  print(z)