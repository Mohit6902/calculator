import math
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

# History list
history = []

def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y): return "❌ Cannot divide by zero" if y == 0 else x / y
def power(x, y): return x ** y
def sqrt(x): return math.sqrt(x) if x >= 0 else "❌ Invalid (negative number)"
def modulus(x, y): return x % y

while True:
    print(Fore.CYAN + "\n" + "="*30)
    print(Fore.CYAN + "       🔢 Advanced Calculator")
    print("="*30)
    print(Fore.YELLOW + "1. ➕ Add")
    print("2. ➖ Subtract")
    print("3. ✖ Multiply")
    print("4. ➗ Divide")
    print("5. 🔼 Power (x^y)")
    print("6. √ Square Root")
    print("7. % Modulus")
    print("8. 📜 Show History")
    print("9. ❌ Exit")
    print("="*30)

    choice = input(Fore.GREEN + "👉 Enter choice (1-9 or 'q' to quit): ")

    if choice in ['9', 'q', 'quit']:
        print(Fore.MAGENTA + "👋 Thank you for using the calculator!")
        break

    if choice == '8':  # Show history
        if history:
            print(Fore.BLUE + "\n📜 Calculation History:")
            for i, h in enumerate(history, 1):
                print(f"{i}. {h}")
        else:
            print(Fore.RED + "No history yet.")
        continue

    try:
        if choice == '6':  # Square root requires one number
            num = float(input("Enter number: "))
            result = sqrt(num)
            history.append(f"√{num} = {result}")
        else:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == '1':
                result = add(num1, num2)
                history.append(f"{num1} + {num2} = {result}")
            elif choice == '2':
                result = subtract(num1, num2)
                history.append(f"{num1} - {num2} = {result}")
            elif choice == '3':
                result = multiply(num1, num2)
                history.append(f"{num1} × {num2} = {result}")
            elif choice == '4':
                result = divide(num1, num2)
                history.append(f"{num1} ÷ {num2} = {result}")
            elif choice == '5':
                result = power(num1, num2)
                history.append(f"{num1}^{num2} = {result}")
            elif choice == '7':
                result = modulus(num1, num2)
                history.append(f"{num1} % {num2} = {result}")
            else:
                print(Fore.RED + "❌ Invalid choice, try again!")
                continue

        print(Fore.BLUE + f"✅ Result: {result}")
    except ValueError:
        print(Fore.RED + "❌ Invalid input! Please enter numbers only.")

