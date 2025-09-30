# Program to add or subtract two numbers based on user input

# Get numbers from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Ask user for operation
operation = input("Enter '+' to add or '-' to subtract: ")

if operation == '+':
    result = num1 + num2
    print("The sum is:", result)
elif operation == '-':
    result = num1 - num2
    print("The difference is:", result)
else:
    print("Invalid operation selected.")
