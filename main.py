from calculator import calculate
from errors import CalculationError, ExpressionSyntaxError


def main():
    print("Calculator (type 'exit' to quit)")
    while True:
        try:
            expression = input("> ")
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if expression.strip().lower() == "exit":
            break

        try:
            result = calculate(expression)
            print(str(result).removesuffix(".0"))
        except ExpressionSyntaxError as error:
            print(f"Syntax error: {error}")
        except CalculationError as error:
            print(f"Calculation error: {error}")


if __name__ == "__main__":
    main()
