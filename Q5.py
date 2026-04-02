operation = input("Enter operation (add, subtract, multiply, divide): ")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
def calculator(a, b, operation):
    match operation:
        case "add":
            print(f"{a} + {b} = {a + b}")
        case "subtract":
            print(f"{a} - {b} = {a - b}")
        case "multiply":
            print(f"{a} * {b} = {a * b}")
        case "divide":
            if b == 0:
                print("INFINITE")
            else:
                print(f"{a} / {b} = {a / b}")
        case _:
            print("Invalid operation")
calculator(a, b, operation)