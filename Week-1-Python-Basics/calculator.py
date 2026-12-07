# A simple calculator for two numbers.

# Ask the user for two numbers and an operator.
first_number = float(input("Enter the first number: "))
operator = input("Enter an operator (+, -, *, /): ")
second_number = float(input("Enter the second number: "))

# Choose the calculation based on the operator.
if operator == "+":
    answer = first_number + second_number
    print("Answer:", answer)
elif operator == "-":
    answer = first_number - second_number
    print("Answer:", answer)
elif operator == "*":
    answer = first_number * second_number
    print("Answer:", answer)
elif operator == "/":
    if second_number == 0:
        print("Error: Cannot divide by zero.")
    else:
        answer = first_number / second_number
        print("Answer:", answer)
else:
    print("Error: Please enter a valid operator.")
