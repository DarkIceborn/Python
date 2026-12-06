# Nested lists are lists that contain other lists as elements. They can be used to represent complex data structures, such as matrices or multi-dimensional arrays. In Python, you can create a nested list by including lists within a list.

# Nested List in a Dictionary: A nested list can also be used as a value in a dictionary. This allows you to associate multiple values with a single key.
travel_log = {
    "France": ["Paris", "Lille", "Dijon"],
    "Germany": ["Berlin", "Hamburg", "Munich"]
}

# Retrieving Values from a Nested List in a Dictionary: You can access the values in a nested list by using the key to retrieve the list, and then using an index to access the specific element within that list.
print(travel_log["France"][0])  # Output: Paris
print(travel_log["Germany"][1])  # Output: Hamburg

# Nested Dictionaries: A nested dictionary is a dictionary that contains other dictionaries as values. This allows you to create more complex data structures and organize your data in a hierarchical manner.
nested_dict = {
    "France": {
        "capital": "Paris",
        "cities": ["Paris", "Lille", "Dijon"]
    },
    "Germany": {
        "capital": "Berlin",
        "cities": ["Berlin", "Hamburg", "Munich"]
    }
}
print(nested_dict["France"]["capital"])  # Output: Paris
print(nested_dict["Germany"]["cities"][0])  # Output: Berlin
