states_of_america = [
    "Alabama",
    "Alaska",
    "Arizona",
    "Arkansas",
    "California",
    "Colorado",
    "Connecticut",
    "Delaware",
    "Florida",
    "Georgia",
    "Hawaii",
    "Idaho",
    "Illinois",
    "Indiana",
    "Iowa",
    "Kansas",
    "Kentucky",
    "Louisiana",
    "Maine",
    "Maryland",
    "Massachusetts",
    "Michigan",
    "Minnesota",
    "Mississippi",
    "Missouri",
    "Montana",
    "Nebraska",
    "Nevada",
    "New Hampshire",
    "New Jersey",
    "New Mexico",
    "New York",
    "North Carolina",
    "North Dakota",
    "Ohio",
    "Oklahoma",
    "Oregon",
    "Pennsylvania",
    "Rhode Island",
    "South Carolina",
    "South Dakota",
    "Tennessee",
    "Texas",
    "Utah",
    "Vermont",
    "Virginia",
    "Washington",
    "West Virginia",
    "Wisconsin",
    "Wyoming"
]

# Indexing starts at 0, so the first item in the list is at index 0, the second item is at index 1, and so on. The last item in the list is at index -1.
states_of_america[0]  # Returns 'Alabama'
states_of_america[1]  # Returns 'Alaska'
states_of_america[-1]  # Returns 'Wyoming'

# Adding items to a List
states_of_america.append("Washington D.C.")  # Adds 'Washington D.C.' to the end of the list

# Removing items from a List
states_of_america.remove("Washington D.C.")  # Removes 'Washington D.C.' from the list

# Sorting a List
states_of_america.sort()  # Sorts the list in alphabetical order

# Reversing a List
states_of_america.reverse()  # Reverses the order of the list

# Finding the length of a List
len(states_of_america)  # Returns the number of items in the list

# Slicing a List
first_five_states = states_of_america[:5]  # Returns the first five states
last_five_states = states_of_america[-5:]  # Returns the last five states
some_states = states_of_america[10:15]  # Returns states from index 10 to 14

# Nested List
fruits = ["Apple", "Banana", "Cherry"]
vegetables = ["Carrot", "Broccoli", "Spinach"]
fruits_and_vegetables = [fruits, vegetables]  # Creates a nested list containing fruits and vegetables

