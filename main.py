"""
Calculator CLI Application
Simple command-line interface for the calculator
"""

from calculator import Calculator


def print_menu():
    """Display the calculator menu."""
    print("\n" + "="*40)
    print("         SIMPLE CALCULATOR")
    print("="*40)
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Modulo")
    print("7. Exit")
    print("="*40)


def get_numbers():
    """Get two numbers from user input."""
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        return num1, num2
    except ValueError:
        print("Error: Please enter valid numbers")
        return None, None


def main():
    """Main function to run the calculator."""
    calc = Calculator()
    
    while True:
        print_menu()
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == '7':
            print("\nThank you for using Calculator! Goodbye!")
            break
        
        if choice in ['1', '2', '3', '4', '5', '6']:
            num1, num2 = get_numbers()
            
            if num1 is None:
                continue
            
            try:
                if choice == '1':
                    result = calc.add(num1, num2)
                    print(f"\n{num1} + {num2} = {result}")
                elif choice == '2':
                    result = calc.subtract(num1, num2)
                    print(f"\n{num1} - {num2} = {result}")
                elif choice == '3':
                    result = calc.multiply(num1, num2)
                    print(f"\n{num1} * {num2} = {result}")
                elif choice == '4':
                    result = calc.divide(num1, num2)
                    print(f"\n{num1} / {num2} = {result}")
                elif choice == '5':
                    result = calc.power(num1, num2)
                    print(f"\n{num1} ^ {num2} = {result}")
                elif choice == '6':
                    result = calc.modulo(num1, num2)
                    print(f"\n{num1} % {num2} = {result}")
            except ValueError as e:
                print(f"\nError: {e}")
        else:
            print("\nError: Invalid choice. Please select 1-7")


if __name__ == "__main__":
    main()
