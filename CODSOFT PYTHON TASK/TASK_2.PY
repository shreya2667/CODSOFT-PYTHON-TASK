
def calculator():
    print("Simple Calculator")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        choice = int(input("Enter your choice (1/2/3/4): "))

        if choice == 1:
            result = num1 + num2
            print(f"{num1} + {num2} = {result}")
        elif choice == 2:
            result = num1 - num2
            print(f"{num1} - {num2} = {result}")
        elif choice == 3:
            result = num1 * num2
            print(f"{num1} * {num2} = {result}")
        elif choice == 4:
            if num2 != 0:
                result = num1 / num2
                print(f"{num1} / {num2} = {result}")
            else:
                print("Error: Division by zero is not allowed.")
        else:
            print("Invalid choice. Please choose a valid option.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def main():
    calculator()
    again = input("Do you want to calculate again? (yes/no): ")
    while again.lower() == "yes":
        calculator()
        again = input("Do you want to calculate again? (yes/no): ")
    print("Goodbye!")

if __name__ == "__main__":
    main()