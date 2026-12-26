import numpy as np


def parse_row(text: str, expected_cols: int) -> list[float]:
    """Convert text such as '1 2 3' into a list of floats and check the count."""
    parts = text.split()
    if len(parts) != expected_cols:
        raise ValueError(f"expected {expected_cols} numbers, got {len(parts)}")
    return [float(part) for part in parts]


def read_dimensions(name: str) -> tuple[int, int]:
    """Ask for the number of rows and columns and check that both are positive."""
    while True:
        parts = input(f"Rows and columns of {name} (e.g. 2 3): ").split()
        try:
            if len(parts) != 2:
                raise ValueError
            rows, cols = int(parts[0]), int(parts[1])
            if rows < 1 or cols < 1:
                raise ValueError
            return rows, cols
        except ValueError:
            print("  Please enter two positive whole numbers, such as 2 3.")


def read_matrix(name: str) -> np.ndarray:
    """Ask the user to enter a matrix row by row and return it as a NumPy array."""
    rows, cols = read_dimensions(name)
    print(f"Enter {name} one row at a time, with {cols} numbers separated by spaces.")

    data = []
    for i in range(1, rows + 1):
        while True:
            text = input(f"  Row {i}: ")
            try:
                data.append(parse_row(text, cols))
                break
            except ValueError as err:
                print(f"  Invalid row: {err}. Try again.")

    return np.array(data, dtype=float)