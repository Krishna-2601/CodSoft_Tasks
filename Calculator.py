def calculator():
    print("-----Simple Calculator-----")
    print("Choose your Operation :- +, -, *, /")

    operation= input("operation: ").strip()
    try:
        number1= float(input("Enter the first number :-"))
        number2= float(input("Enter your second number :-"))
    except:
        print("Please enter the valid output")
        return

    if operation == "+":
        result= number1 + number2
    elif operation == "-":
        result= number1 - number2
    elif operation == "*":
        result= number1 * number2
    elif operation == "/":
        result= number1 / number2
    else:
        print("Ivalid operation")
        return

    print(f"Result :- {result}")     

calculator()