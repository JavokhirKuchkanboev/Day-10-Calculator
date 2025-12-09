import art

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def calculator():
    print(art.logo)
    n1 = float(input("What is the first number? "))

    while True:
        # show available operations
        for item in operations:
            print(item)

        operator = input("Pick an operation: ")
        n2 = float(input("What is the next number? "))

        result = operations[operator](n1, n2)
        print(f"{n1} {operator} {n2} = {result}")

        choice = input(f"Type 'y' to continue calculating with {result}, or 'n' to start a new calculation: ")

        if choice == "y":
            n1 = result
        else:
            print("\n" * 20)  # clear screen
            break  # exit loop → function ends

# Loop that restarts calculator safely
while True:
    calculator()








