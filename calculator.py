def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    if n2 == 0:
        raise ValueError("Cannot divide by zero.")
    return n1 / n2

calculations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def calculator():
    should_accumulate = True

    number1 = float(input("Enter the first number: "))

    while should_accumulate:
        for symbol in calculations:
            print(symbol)

        operation = input("Enter the operation (+, -, *, /): ")

        number2 = float(input("Enter the second number: "))

        result = calculations[operation](number1, number2)

        print(f"{number1} {operation} {number2} = {result}")

        choice = input("Type 'y' to continue calculating with the result, or 'n' to start a new calculation: ")
        if choice == 'y':
            number1 = result
        else:
            should_accumulate = False
            number1 = float(input("Enter the first number: "))

    
calculator()

# Recursion: A function that calls itself is called a recursive function. Recursion is a common mathematical and programming concept. It means that a function calls itself. This has the benefit of meaning that you can loop through data to reach a result.





    

   