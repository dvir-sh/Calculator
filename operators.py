from errors import CalculationError


def divide(left, right):
    if right == 0:
        raise CalculationError("Division by zero")
    return left / right


def modulo(left, right):
    if right == 0:
        raise CalculationError("Modulo by zero")
    return left % right


def maximum(left, right):
    return left if left >= right else right


def minimum(left, right):
    return left if left <= right else right


def average(left, right):
    return left / 2 + right / 2


def factorial(value):
    if value < 0 or not value.is_integer():
        raise CalculationError("Factorial requires non negative int")

    result = 1.0
    for number in range(2, int(value) + 1):
        result = check_result(result * number)
    return result


def digit_sum(value):
    if value <= 0:
        raise CalculationError("Digit sum requires a positive number")

    digits = format(value, ".15g").split("e")[0]
    result = 0
    for char in digits:
        if char.isdigit():
            result += int(char)
    return result


def check_result(value):
    if isinstance(value, complex):
        raise CalculationError("Result is not a real number")
    if not -float("inf") < value < float("inf"):
        raise CalculationError("Number is outside supported range")
    return value


def run_operation(operation, *operands):
    try:
        return check_result(operation(*operands))
    except OverflowError as error:
        raise CalculationError("Result too large") from error
    except ArithmeticError as error:
        raise CalculationError(str(error)) from error


BINARY_OPERATORS = {
    "+": (1, lambda left, right: left + right),
    "-": (1, lambda left, right: left - right),
    "*": (2, lambda left, right: left * right),
    "/": (2, divide),
    "^": (3, pow),
    "%": (4, modulo),
    "$": (5, maximum),
    "&": (5, minimum),
    "@": (5, average),
}

PREFIX_OPERATORS = {"~": lambda value: -value}
POSTFIX_OPERATORS = {"!": factorial, "#": digit_sum}
