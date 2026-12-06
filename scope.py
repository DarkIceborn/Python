# Scope means the context in which a variable is defined. In Python, there are four types of variable scope:

#1. Local Scope: Variables defined inside a function have a local scope and can only be accessed within that function.
#2. Enclosing Scope: Variables defined in an enclosing function have an enclosing scope and can be accessed by nested functions.
#3. Global Scope: Variables defined at the top level of a module or script have a global scope and can be accessed from anywhere in the module.
#4. Built-in Scope: Variables that are built into Python have a built-in scope and

enemies = 1

def increase_enemies():
    global enemies  # This tells Python to use the global variable 'enemies'
    enemies += 1
    print(f"Enemies inside function: {enemies}")

increase_enemies()
print(f"Enemies outside function: {enemies}")