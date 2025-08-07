print("Welcome to the Enhanced Calculator")
print("You can perform operations like +,-,* or /. ")
print("Type 'Exit' at any time to quit")
while True:
    try:
        num1_input = input("Enter your first number:")
        if num1_input.lower() == 'exit':
            print("All the best")
            break
        num1 = float(num1_input)
    except ValueError:
        print("Invalid input. please enter a numeric number.")
        continue
    try:
        num2_input = input("Enter your second number:")
        if num2_input.lower() == 'exit':
            print("All the best")
            break
        num2 = float(num2_input)
    except ValueError:
        print("Invalid input, Please enter a numeric number.")
        continue
    operation = input("Enter an operation (+,-,*,/,%,**):").strip()
    if operation.lower() == 'exit':
        print("All the best")
        break
    if operation == "+":
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
    elif operation == "-":
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
    elif operation == "*":
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
    elif operation == "/":
        if num2 !=0:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
        else:
            print("Cannot divide by zero")
    elif operation == "%":
        if num2 !=0:
            result = num1 % num2
            print(f"{num1} % {num2} = {result}")
        else:
            print("Cannot print by zero")
    elif operation == "**":
        result = num1 ** num2
        print(f"{num1} ** {num2} = {result}")
    else:
        print("please the valid operation. THANK YOU")
    print()

