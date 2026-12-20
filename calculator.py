from errors import ExpressionSyntaxError
from lexer import tokenize
from operators import (
    BINARY_OPERATORS,
    POSTFIX_OPERATORS,
    PREFIX_OPERATORS,
    check_result,
    run_operation,
)


class Parser:
    def __init__(self, tokens: list[str]):
        self.tokens = tokens
        self.position = 0

    def parse(self) -> float:
        if not self.tokens:
            raise ExpressionSyntaxError("Empty expression")

        result = self._expression()
        if self._current_token() is not None:
            raise ExpressionSyntaxError(
                f"Unexpected token {self._current_token()!r}"
            )
        return result

    def _current_token(self):
        if self.position < len(self.tokens):
            return self.tokens[self.position]
        return None

    def _take_token(self):
        token = self._current_token()
        self.position += 1
        return token

    def _parse_sign(self):
        """Count minus signs to determine the sign. """
        count = 0
        while self._current_token() == "-":
            self._take_token()
            count += 1

        if count % 2 == 0:
            return 1
        return -1

    def _expression(self, minimum=1, at_start=True):
        """Calculate an expression while accounting for priorities."""
        if at_start and self._current_token() == "-":
            sign = self._parse_sign()
            if not self._can_start_operand():
                raise ExpressionSyntaxError(
                    "Expected number or '(' after unary minus"
                )

            # Calculate powers before applying unary minus.
            left = sign * self._expression(3, at_start=False)
        else:
            left = self._operand()

        while self._current_token() in BINARY_OPERATORS:
            priority, operation = BINARY_OPERATORS[self._current_token()]
            if priority < minimum:
                break

            self._take_token()

            # Operators with the same priority are calculated left to right.
            right = self._expression(priority + 1, at_start=False)
            left = run_operation(operation, left, right)

        return left

    def _operand(self):
        """ Handle prefix and postfix operators."""
        if self._current_token() in PREFIX_OPERATORS:
            operation = PREFIX_OPERATORS[self._take_token()]
            value = self._read_operand(number_only=True)
            value = run_operation(operation, value)
        else:
            value = self._read_operand()

        while self._current_token() in POSTFIX_OPERATORS:
            operation = POSTFIX_OPERATORS[self._take_token()]
            value = run_operation(operation, value)
        return value

    def _can_start_operand(self):
        """Check for a valid operand after unary minus."""
        token = self._current_token()
        return token == "(" or self._is_number(token)

    @staticmethod
    def _is_number(token):
        return token is not None and (token[0].isdigit() or token[0] == ".")

    def _read_operand(self, number_only=False):
        sign = self._parse_sign()
        token = self._current_token()

        if self._is_number(token):
            value = check_result(float(self._take_token()))
        elif token == "(" and not number_only:
            self._take_token()
            value = self._expression()
            if self._current_token() != ")":
                raise ExpressionSyntaxError("Expected ')'")
            self._take_token()
        else:
            expected = "a number" if number_only else "a number or '('"
            found = repr(token) if token is not None else "end of expression"
            raise ExpressionSyntaxError(
                f"Expected {expected}, found {found}"
            )

        return sign * value


def calculate(expression: str) -> float:
    try:
        return Parser(tokenize(expression)).parse()
    except RecursionError as error:
        raise ExpressionSyntaxError("Expression is too long") from error
