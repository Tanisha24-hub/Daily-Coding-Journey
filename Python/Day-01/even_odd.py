"""Day 01: Check whether an integer is even or odd."""


def even_or_odd(number: int) -> str:
    """Return a readable even/odd result for an integer."""
    if number % 2 == 0:
        return f"{number} is even."
    return f"{number} is odd."


def main() -> None:
    try:
        number = int(input("Enter an integer: "))
    except ValueError:
        print("Please enter a valid integer.")
        return

    print(even_or_odd(number))


if __name__ == "__main__":
    main()
