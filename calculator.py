while True:
    print("Please choose an operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == '5':
        print("Goodbye!")
        break

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        result = num1 + num2
        print("The sum of", num1, "and", num2, "is", result)
    elif choice == '2':
        result = num1 - num2
        print("The difference of", num1, "and", num2, "is", result)
    elif choice == '3':
        result = num1 * num2
        print("The product of", num1, "and", num2, "is", result)
    elif choice == '4':
        result = num1 / num2
        print("The quotient of", num1, "and", num2, "is", result)
    else:
        print("Invalid choice")

    input("Press Enter to return to the main menu...")