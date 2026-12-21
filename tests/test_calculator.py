import pytest

from calculator import calculate
from errors import CalculationError, ExpressionSyntaxError


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("2+5*3", 17),
        ("7@3!", 6.5),
        ("7$2", 7),
        ("7&2", 2),
        ("2@4", 3),
        ("2^3^2", 64),
        ("8/4*2", 4),
        ("8%3", 2),
        ("-2^2", -4),
        ("--2^2", 4),
        ("-3!", -6),
        ("-5-3*5", -20),
        ("2--3", 5),
        ("2---3", -1),
        ("2+-2", 0),
        ("2+---3", -1),
        ("2---2", 0),
        ("2*-3", -6),
        ("2^-3", 0.125),
        ("2*-(3+4)", -14),
        ("2--(3+4)", 9),
        ("2+--(3+4)", 9),
        ("2+-2^2", 6),
        ("2+(-2)^2", 6),
        ("2*(-3)^2", 18),
        ("~3", -3),
        ("~-3", 3),
        ("~--3", -3),
        ("~-3!", 6),
        ("3+~-3", 6),
        ("2---3!", -4),
        ("0!", 1),
        ("3!!", 720),
        (".5 + 2.", 2.5),
        ("\t 2 +\t3 ", 5),
    ],
)
def test_simple_expressions(expression, expected):
    assert calculate(expression) == pytest.approx(expected)


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("2 + --(3+4) * 2^2 - 6/3", 28),
        ("((2+3)*4) - (6/2) + 5^2", 42),
        ("10 + 2*(3+4) - (8%3)^2", 20),
        ("2 + (-2)^2 * (3 + 1)", 18),
        ("(2 + 3) * (4 - 1) + 8 / 2", 19),
        ("2 ^ 3 ^ 2 + (10 - 4) / 2", 67),
        ("(8 / 4 * 2) + (6 - 3) * 5", 19),
        ("2 + (7 $ 2 & 4) * (3 + 1)", 18),
        ("(2 @ 4 @ 8) * 2 + (5 - 1)", 15),
        ("2 ^ (9 % 4) + (3 $ 5) * 2", 12),
        ("2 ^ 9 % 4 + (3 + 5) * 2", 18),
        ("(3 + 2)! / (2 + 3) + 4 * 2", 32),
        ("~-3! + (2 * 4) - (7 & 2)", 12),
        ("--2^2 + (3 * 4) - (5 - 1)", 12),
        ("2 + -2^2 + (3 - 1) * 4", 14),
        ("2 * -(3 + 4) + (5 * 3) - 1", 0),
        ("(2--(3 + 4)) * (5 - 2) / 3", 9),
        ("2 + ---3 + (4 @ 8) * (2 + 1)", 17),
        ("(1.5 + 2.5) * (3.2 - 1.2) / 2", 4),
        ("2^-3 + ((6 + 2) / 4) * 1.5", 3.125),
        ('((4 + 2) * 3) - (5 % 2) + 7 / 2', 20.5),
        ('2 * --(3 + 5) - 4^2 + 3', 3),
        ('(-3 + 5)^3 + (9 & 4) * 2', 16),
        ('6@2 + (3! * 2) - 4^2', 0),
        ('(7$3)*2 + (8&5) - 3^2', 10),
        ('--(2 + 3) * 4 - (6 @ 2)^2', 4),
        ('3 + ~--4 + (2*5) - 1', 8),
        ('(~--3 + 8) * (2+4) / 3', 10),
        ('2^-2 * (8+4) + (5%3)', 5),
        ('(3+2)! / (2^3 + 2) + 7', 19),
    ],
)
def test_complex_expressions(expression, expected):
    assert len(expression) >= 20
    assert calculate(expression) == pytest.approx(expected)


@pytest.mark.parametrize(
    "expression",
    [
        "",
        " \t ",
        "hello",
        "+2",
        "2++2",
        "2-+2",
        "-~3",
        "--~--3",
        "~~3",
        "~-~3",
        "4~@3",
        "2^*3",
        "3^*2",
        "()",
        "2+[3]",
        "2+{3}",
        "2+(3",
        "2+3)",
        "2(3)",
        "2 +",
        "1 2",
        "1.2.3",
        "~(3+4)",
        "2*-~3",
    ],
)
def test_invalid_syntax(expression):
    with pytest.raises(ExpressionSyntaxError):
        calculate(expression)


@pytest.mark.parametrize(
    "expression",
    [
        "2--3!",
        "~--3!",
        "(-3)!",
        "2/0",
        "5%0",
        "2.5!",
        "(-2)^0.5",
        "0^-1",
        "10^1000",
        "100000000000000000000!",
    ],
)
def test_undefined_calculations(expression):
    with pytest.raises(CalculationError):
        calculate(expression)


def test_too_many_parentheses():
    expression = "(" * 2000 + "1" + ")" * 2000
    with pytest.raises(ExpressionSyntaxError):
        calculate(expression)


@pytest.mark.parametrize(
    "expression, expected",
    [
        ("123#", 6),
        ("99##", 9),
        ("2.3#", 5),
        ("-123#", -6),
        ("(12+21)#", 6),
        ("2*123#", 12),
        ("12#^2", 9),
        ("12^2#", 144),
    ],
)
def test_digit_sum(expression, expected):
    assert calculate(expression) == pytest.approx(expected)


@pytest.mark.parametrize("expression", ["0#", "(-12)#", "2+-12#"])
def test_invalid_digit_sum(expression):
    with pytest.raises(CalculationError):
        calculate(expression)


def test_digit_sum_float_precision():
    assert calculate("(0.1+0.2)#") == 3
