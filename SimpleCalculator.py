while True:
    n1 = float(input("\nEnter the first number: "))
    n2 = float(input("Enter the second number: "))

    print("\nSelect operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

    ch = input("Enter your choice (1/2/3/4/5): ")

    if ch == '1' or ch == '+':
        print(f"The result is: {n1 + n2}")
    elif ch == '2' or ch == '-':
        print(f"The result is: {n1 - n2}")
    elif ch == '3' or ch == '*':
        print(f"The result is: {n1 * n2}")
    elif ch == '4' or ch == '/':
        if n2 != 0:
            print(f"The result is: {n1 / n2}")
        else:
            print("Error: Division by zero is not allowed.")
    elif ch == '5':
        print("Exiting calculator. Goodbye!")
        break
    else:
        print("Invalid choice. Please select a valid operation.")
