# Functions are a block of code that is designed to perform a specific task. They help break our program into smaller and modular chunks. As our program grows larger and larger, functions make it more organized and manageable. Furthermore, it avoids repetition and makes the code reusable.

def my_function(): # Define a function named my_function
    print("Hello from a function")

my_function() #Call the function

# Functions with Inputs
def my_function_with_input(name):
    print("Hello " + name)

my_function_with_input("Alice")

# Functions with Outputs
def my_function_with_output(x):
    return 5 * x

def format_name(first_name, last_name):
    format_first_name = first_name.title()
    format_last_name = last_name.title()

    return f"{format_first_name} {format_last_name}"

formatted_name = format_name("john", "doe")
print(formatted_name)

# When you call a function that has a return statement, the function will send back the result to the caller. You can store this result in a variable or use it directly.

result = my_function_with_output(3)
print(result)

# Parameters are variables that are passed into a function. They allow us to pass information into functions and make them more flexible.
# Arguments are the values that are passed into the function when it is called. They are assigned to the corresponding parameters in the function definition.

# Functions with Multiple Parameters
def greet(name, location):
    print("Hello " + name + ", how is the weather in " + location + "?")

greet("Bob", "New York")

# Positional Arguments: The order of the arguments matters. The first argument is assigned to the first parameter, the second argument to the second parameter, and so on.
greet("Alice", "Los Angeles")

# Keyword Arguments: The order of the arguments does not matter. We can specify which parameter each argument should be assigned to by using the parameter name.
greet(name="Charlie", location="Los Angeles")

# Multiple Return Values: A function can return multiple values as a tuple. We can unpack the returned values into separate variables.
def get_name_and_age():
    """Take no parameters and return a name and age.""" # Docstring: A docstring is a string that describes what the function does. It is placed at the beginning of the function and is enclosed in triple quotes.
    name = "Alice"
    age = 30
    return name, age

name, age = get_name_and_age()
print("Name:", name)
print("Age:", age) 


