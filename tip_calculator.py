print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("How much tip would you like to give? 10, 12, or 15? "))
people = int(input("How many people to split the bill? "))

tip_amount = bill * (tip / 100)
total_bill = bill + tip_amount
bill_per_person = total_bill / people
final_amount = round(bill_per_person, 2)

print(f"Each person should pay: ${final_amount}")

"""
The maths behind the tip calculator is as follows:
1. Calculate the tip amount by multiplying the bill by the tip percentage (converted to decimal).
2. Add the tip amount to the original bill to get the total bill.
3. Divide the total bill by the number of people to get the amount each person should pay.
"""