"""A small command-line calculator."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def main() -> None:
    operations = {
        "1": ("Add", add),
        "2": ("Subtract", subtract),
        "3": ("Multiply", multiply),
        "4": ("Divide", divide),
    }

    while True:
        print("\nCalculator")
        for choice, (name, _) in operations.items():
            print(f"{choice}. {name}")
        print("5. Quit")

        choice = input("Choose an option: ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        if choice not in operations:
            print("Please choose an option from 1 to 5.")
            continue

        try:
            a = float(input("Enter the first number: "))
            b = float(input("Enter the second number: "))
            name, operation = operations[choice]
            print(f"Result: {operation(a, b)}")
        except ValueError:
            print("Please enter valid numbers.")
        except ZeroDivisionError as error:
            print(error)


if __name__ == "__main__":
    main()
