# basic calculator program
# get user input
print("Simple calculator")
print("Available operations: +, -, *, /")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("enter operation (+, -, *, /): ")

#perform calculation based on operation
if operation =='+':
    result = num1 + num2
    print(f"{num1} +{num2} = {result}")
elif operation == '-': 
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif operation == '*':
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
elif operation == '/':
    if num2 != 0:  # Check for division by zero
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: Cannot divide by zero!")
else:
    print("Invalid operation! Please use +, -, *, or /.")
    # end of calculator program