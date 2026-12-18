from errors import ExpressionSyntaxError
from operators import BINARY_OPERATORS, POSTFIX_OPERATORS, PREFIX_OPERATORS


DIGITS = "0123456789"
SYMBOLS = set(BINARY_OPERATORS)
SYMBOLS.update(PREFIX_OPERATORS)
SYMBOLS.update(POSTFIX_OPERATORS)
SYMBOLS.update(("(", ")"))


def tokenize(expression: str) -> list[str]:
    tokens = []
    position = 0

    while position < len(expression):
        char = expression[position]
        if char in " \t":
            position += 1
        elif char in DIGITS or char == ".":
            start = position
            has_dot = False

            while position < len(expression):
                char = expression[position]
                if char == "." and not has_dot:
                    has_dot = True
                elif char not in DIGITS:
                    break
                position += 1

            number = expression[start:position]
            if number == ".":
                raise ExpressionSyntaxError(
                    f"Invalid character '.' in position {start + 1}"
                )
            tokens.append(number)
        elif char in SYMBOLS:
            tokens.append(char)
            position += 1
        else:
            raise ExpressionSyntaxError(
                f"Invalid character {char!r} in position {position + 1}"
            )

    return tokens
