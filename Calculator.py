# Simple Calculator Program

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero is not allowed."
    return x / y

def main():
    print("===== Calculator =====")
    print("Select operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("=============================")

    # Input numbers
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("⚠️ Invalid input! Please enter numeric values.")
        return

    # Input operation choice
    choice = input("Enter operation (1/2/3/4 or +, -, *, /): ")

    # Perform calculation
    if choice in ('1', '+'):
        result = add(num1, num2)
        print(f"\n✅ Result: {num1} + {num2} = {result}")
    elif choice in ('2', '-'):
        result = subtract(num1, num2)
        print(f"\n✅ Result: {num1} - {num2} = {result}")
    elif choice in ('3', '*'):
        result = multiply(num1, num2)
        print(f"\n✅ Result: {num1} × {num2} = {result}")
    elif choice in ('4', '/'):
        result = divide(num1, num2)
        print(f"\n✅ Result: {num1} ÷ {num2} = {result}")
    else:
        print("⚠️ Invalid operation choice!")

if __name__ == "__main__":
    main()
