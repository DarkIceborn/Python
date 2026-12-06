# Break: Exit the loop when the number is 3.
# Execution continues after the loop.
for number in range(1, 6):
    if number == 3:
        break
    print(number)

print("The loop has ended.")

# Output:
# 1
# 2
# The loop has ended.

# Continue: Skip the rest of the current iteration when the number is 3.
# The loop moves on to the next number or cycle.
for number in range(1, 6):
    if number == 3:
        continue
    print(number) # It is not executed in case of 3.

# Output:
# 1
# 2
# 4
# 5

# Pass: Do nothing when the number is 3.
# Use it as a placeholder when a block needs a statement.
# Execution continues with print(number), so 3 is printed too.
for number in range(1, 6):
    if number == 3:
        pass
    print(number)

# Output:
# 1
# 2
# 3
# 4
# 5