class CalculatorError(Exception):
    pass


class ExpressionSyntaxError(CalculatorError):
    pass


class CalculationError(CalculatorError):
    pass
