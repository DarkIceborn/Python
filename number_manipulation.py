# BMI Calculator
height = float(input("Enter your height in meters: "))
weight = float(input("Enter your weight in kilograms: "))
bmi = weight / (height ** 2)
print(f"Your BMI is: {bmi:.2f}")

#.2f is a format specifier that rounds the BMI value to two decimal places for better readability.

# Flooring the BMI value to the nearest whole number
floored_bmi = int(bmi)

# Rounding the BMI value to the nearest whole number
rounded_bmi = round(bmi)

print(f"Your floored BMI is: {floored_bmi}")
print(f"Your rounded BMI is: {rounded_bmi}")

# User scores a point
score = 0
score += 1  # Incrementing the score by 1
print(f"Your score is: {score}")