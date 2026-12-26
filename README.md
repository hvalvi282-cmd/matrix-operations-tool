# Matrix Operations Tool

An interactive command-line tool that uses NumPy to add, subtract, multiply, and transpose matrices, and to calculate determinants.

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

Choose an option from the menu, enter the size of each matrix, then enter each row with its numbers separated by spaces.

## Example

A = [[1, 2], [3, 4]] and B = [[5, 6], [7, 8]]

- A + B = [[6, 8], [10, 12]]
- A x B = [[19, 22], [43, 50]]
- Determinant of A = -2

## Project structure

- `src/matrix_input.py`: reads and validates matrices from the user
- `src/operations.py`: addition, subtraction, multiplication, transpose, and determinant
- `src/display.py`: formats matrices and the menu
- `main.py`: interactive menu