import numpy as np


def _require_same_shape(a: np.ndarray, b: np.ndarray, operation: str) -> None:
    if a.shape != b.shape:
        raise ValueError(
            f"{operation} needs matrices of the same size, got "
            f"{a.shape[0]}x{a.shape[1]} and {b.shape[0]}x{b.shape[1]}"
        )


def add(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Add two matrices element by element."""
    _require_same_shape(a, b, "addition")
    return a + b


def subtract(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Subtract matrix b from matrix a element by element."""
    _require_same_shape(a, b, "subtraction")
    return a - b


def multiply(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Multiply two matrices (matrix product)."""
    if a.shape[1] != b.shape[0]:
        raise ValueError(
            f"cannot multiply a {a.shape[0]}x{a.shape[1]} matrix by a "
            f"{b.shape[0]}x{b.shape[1]} matrix: the columns of the first "
            f"must equal the rows of the second"
        )
    return a @ b


def transpose(a: np.ndarray) -> np.ndarray:
    """Swap rows and columns."""
    return a.T


def determinant(a: np.ndarray) -> float:
    """Return the determinant of a square matrix."""
    if a.shape[0] != a.shape[1]:
        raise ValueError(
            f"determinant needs a square matrix, got {a.shape[0]}x{a.shape[1]}"
        )
    value = float(np.linalg.det(a))
    # Very small results such as 1e-15 come from floating-point rounding, so treat them as zero
    if abs(value) < 1e-10:
        return 0.0
    return value