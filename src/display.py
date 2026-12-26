import numpy as np


def format_matrix(m: np.ndarray, decimals: int = 2) -> str:
    """Return a matrix as aligned text with brackets around each row."""
    # Adding 0.0 turns -0.0 into 0.0 so it doesn't print as "-0.00"
    cells = [[f"{value + 0.0:.{decimals}f}" for value in row] for row in m]
    width = max(len(cell) for row in cells for cell in row)

    lines = []
    for row in cells:
        joined = "  ".join(cell.rjust(width) for cell in row)
        lines.append(f"[ {joined} ]")
    return "\n".join(lines)


def print_matrix(title: str, m: np.ndarray) -> None:
    print(f"\n{title} ({m.shape[0]}x{m.shape[1]}):")
    print(format_matrix(m))


def print_scalar(title: str, value: float) -> None:
    print(f"\n{title}: {value + 0.0:.4f}")


def print_menu() -> None:
    print("\n========== Matrix Operations Tool ==========")
    print("1. Add two matrices")
    print("2. Subtract two matrices")
    print("3. Multiply two matrices")
    print("4. Transpose a matrix")
    print("5. Determinant of a matrix")
    print("0. Exit")