# Calculator

A python calculator that supports mathematical expressions with custom operators, parentheses and different types of minuses.

## Usage

Run the calculator with this:

```bash
python main.py
```

Enter an expression or `exit` to quit.

## Operators

The calculator works with:

Basic operations: `+`, `-`, `*`, `/`, `^`, `%`
Maximum `$`, minimum (`&`) and average `@`
Negative `~`, factorial `!` and digit sum `#`
## Tests

Install the development requirements:

```bash
python -m pip install -r requirements-dev.txt
```

Run the tests:

```bash
python -m pytest -v
```

Check the code with Flake8:

```bash
python -m flake8 calculator.py lexer.py operators.py errors.py main.py tests
```

The project also has GitHub Actions that run the tests and lint checks automatically.