from src.matrix_input import read_matrix
from src.operations import add, subtract, multiply, transpose, determinant
from src.display import print_menu, print_matrix, print_scalar


def handle_binary(symbol: str, operation) -> None:
    """Read two matrices, apply an operation, and show the result."""
    a = read_matrix("matrix A")
    b = read_matrix("matrix B")
    result = operation(a, b)
    print_matrix(f"Result of A {symbol} B", result)


def handle_transpose() -> None:
    a = read_matrix("matrix A")
    print_matrix("Matrix A", a)
    print_matrix("Transpose of A", transpose(a))


def handle_determinant() -> None:
    a = read_matrix("matrix A")
    print_matrix("Matrix A", a)
    print_scalar("Determinant of A", determinant(a))


def main() -> None:
    actions = {
        "1": lambda: handle_binary("+", add),
        "2": lambda: handle_binary("-", subtract),
        "3": lambda: handle_binary("x", multiply),
        "4": handle_transpose,
        "5": handle_determinant,
    }

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye.")
            break

        action = actions.get(choice)
        if action is None:
            print("Please choose a number from the menu.")
            continue

        try:
            action()
        except ValueError as err:
            # Shows the problem (such as mismatched sizes) and returns to the menu
            print(f"\nError: {err}")


if __name__ == "__main__":
    main()