def calculator():
    print("Simple Calculator")
    print("================")
    print("Operations:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exponentiation (^)")
    
    while True:
        try:
            # Get user input
            num1 = float(input("\nEnter first number: "))
            num2 = float(input("Enter second number: "))
            operation = input("Enter operation (1/2/3/4/5): ")
            
            # Perform calculation based on operation
            if operation == '1':
                result = num1 + num2
                print(f"\n{num1} + {num2} = {result}")
            elif operation == '2':
                result = num1 - num2
                print(f"\n{num1} - {num2} = {result}")
            elif operation == '3':
                result = num1 * num2
                print(f"\n{num1} * {num2} = {result}")
            elif operation == '4':
                if num2 == 0:
                    print("\nError: Cannot divide by zero!")
                else:
                    result = num1 / num2
                    print(f"\n{num1} / {num2} = {result}")
            elif operation == '5':
                result = num1 ** num2
                print(f"\n{num1} ^ {num2} = {result}")
            else:
                print("\nInvalid operation! Please choose 1, 2, 3, 4, or 5")
            
            # Ask if user wants to continue
            again = input("\nDo you want to perform another calculation? (yes/no): ")
            if again.lower() != 'yes':
                print("\nThank you for using the calculator!")
                break
                
        except ValueError:
            print("\nError: Please enter valid numbers!")
        except Exception as e:
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    calculator()