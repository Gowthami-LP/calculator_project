from calculator.addition import add
from calculator.multiplication import multiply
from calculator.subtraction import sub


def main() -> None:
    print(f"add(10, 20) = {add(10, 20)}")
    print(f"sub(20, 10) = {sub(20, 10)}")
    print(f"multiply(10, 20) = {multiply(10, 20)}")


if __name__ == "__main__":
    main()
