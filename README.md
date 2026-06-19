# Simple Calculator Application

A lightweight Python calculator with both CLI and programmatic interfaces.

## Features

- ✅ Basic arithmetic operations (Add, Subtract, Multiply, Divide)
- ✅ Advanced operations (Power, Modulo)
- ✅ Error handling for edge cases (division by zero)
- ✅ Interactive CLI menu
- ✅ Comprehensive unit tests

## Project Structure

```
.
├── calculator.py       # Core calculator logic
├── main.py            # CLI application entry point
├── test_calculator.py # Unit tests
├── requirements.txt   # Python dependencies
└── README.md          # This file
```

## Installation

1. Install Python 3.6+
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Run Interactive CLI

```bash
python main.py
```

Then select an operation from the menu (1-7) and enter two numbers.

### Use as a Module

```python
from calculator import Calculator

# Basic operations
result = Calculator.add(5, 3)        # 8
result = Calculator.subtract(5, 3)   # 2
result = Calculator.multiply(5, 3)   # 15
result = Calculator.divide(10, 2)    # 5.0

# Advanced operations
result = Calculator.power(2, 3)       # 8
result = Calculator.modulo(10, 3)    # 1
```

## Running Tests

```bash
pytest test_calculator.py
```

Or with verbose output:

```bash
pytest test_calculator.py -v
```

## Supported Operations

| Symbol | Operation | Example |
|--------|-----------|---------|
| `+` | Addition | 5 + 3 = 8 |
| `-` | Subtraction | 5 - 3 = 2 |
| `*` | Multiplication | 5 * 3 = 15 |
| `/` | Division | 10 / 2 = 5 |
| `^` | Power | 2 ^ 3 = 8 |
| `%` | Modulo | 10 % 3 = 1 |

## License

MIT License
