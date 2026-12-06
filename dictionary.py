# Dictionaries are used to store data values in key:value pairs.

programming_languages = {
  "Python": "A high-level programming language.",
    "JavaScript": "A programming language commonly used in web development.",
    "Java": "A high-level, class-based, object-oriented programming language.",
    "C++": "A general-purpose programming language created as an extension of the C programming language.",
}

# Retrieve an item from the dictionary
print(programming_languages["Python"]) # Output: A high-level programming language.

# Retrieving a key:value pair from the dictionary
print("Python:", programming_languages["Python"]) # Output: Python: A high-level programming language.

# Add a new item to the dictionary
programming_languages["Ruby"] = "A dynamic, open source programming language with a focus on simplicity and productivity."

# Remove an item from the dictionary
del programming_languages["C++"] # Output: {'Python': 'A high-level programming language.', 'JavaScript': 'A programming language commonly used in web development.', 'Java': 'A high-level, class-based, object-oriented programming language.', 'Ruby': 'A dynamic, open source programming language with a focus on simplicity and productivity.'}

# Wiping out the entire dictionary
programming_languages = {}

# Loop through only the keys in the dictionary
for key in programming_languages:
    print(key) # Output: Python, JavaScript, Java, Ruby

# Loop through only the values in the dictionary
for x in programming_languages:
    print(programming_languages[x]) # Output: A high-level programming language., A programming language commonly used in web development., A high-level, class-based, object-oriented programming language., A dynamic, open source programming language with a focus on simplicity and productivity.
  
# Loop through both keys and values in the dictionary
for key, value in programming_languages.items():
    print(key, ":", value) # Output: Python : A high-level programming language., JavaScript : A programming language commonly used in web development., Java : A high-level, class-based, object-oriented programming language., Ruby : A dynamic, open source programming language with a focus on simplicity and productivity.

# Use a variable inside [] to retrieve the value for the key it holds.
key = "Python"
print(programming_languages[key]) # Output: A high-level programming language.