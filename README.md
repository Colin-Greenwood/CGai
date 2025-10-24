# Simple Python Calculator

A command-line calculator application built with Python that performs basic arithmetic operations.

## Features

- Basic arithmetic operations:
  - Addition (+)
  - Subtraction (-)
  - Multiplication (*)
  - Division (/)
  - Exponentiation (^)
- Decimal number support
- Error handling for invalid inputs
- Division by zero protection
- Continuous calculation mode
- User-friendly interface

## Requirements

- Python 3.11 or higher
- Virtual environment (recommended)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Colin-Greenwood/CGai.git
cd CGai
```

2. Create and activate a virtual environment:
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/macOS
python3 -m venv .venv
source .venv/bin/activate
```

## Usage

1. Run the calculator:
```bash
python calculator.py
```

2. Follow the on-screen prompts:
   - Enter your first number
   - Enter your second number
   - Choose an operation (1-5)
   - View the result
   - Choose whether to perform another calculation

Example interaction:
```
Simple Calculator
================
Operations:
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)

Enter first number: 10
Enter second number: 5
Enter operation (1/2/3/4): 1

10 + 5 = 15

Do you want to perform another calculation? (yes/no):
```

## Error Handling

The calculator includes error handling for:
- Invalid number inputs
- Invalid operation selection
- Division by zero
- General exceptions

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the [MIT License](LICENSE).

## Author

Colin-Greenwood