# Program 1: Simple Calculator

num1 = float(input("Enter first number: "))
op = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if op == "+":
    print("Answer:", num1 + num2)
elif op == "-":
    print("Answer:", num1 - num2)
elif op == "*":
    print("Answer:", num1 * num2)
elif op == "/":
    if num2 == 0:
        print("Error: Cannot divide by zero!")
    else:
        print("Answer:", num1 / num2)
else:
    print("Invalid operator!")
