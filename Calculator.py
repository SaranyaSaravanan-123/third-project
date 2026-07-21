# Simple Python Console Calculator

# Function for adding two numbers
def add(x, y):
    return x + y

# Function for subtracting two numbers
def subtract(x, y):
    return x - y

# Function for multiplying two numbers
def multiply(x, y):
    return x * y

# Function for dividing two numbers
def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

# Main program loop
print("Select operation:")
print("1. Add\n2. Subtract\n3. Multiply\n4. Divide")

choice = input("Enter choice (1/2/3/4): ")

if choice in ('1', '2', '3', '4'):
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        print(f"Result: {num1} + {num2} = {add(num1, num2)}")
    elif choice == '2':
        print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
    elif choice == '3':
        print(f"Result: {num1} * {num2} = {multiply(num1, num2)}")
    elif choice == '4':
        print(f"Result: {num1} / {num2} = {divide(num1, num2)}")
else:
    print("Invalid Input")