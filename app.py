import argparse


def main():
    parser = argparse.ArgumentParser(description='Absolute value')
    parser.add_argument("number", type=float)
    args = parser.parse_args()
    number = args.number
    try:
        result = abs(number)
    except (ArithmeticError, ValueError) as error:
        parser.error(str(error))
    print(result)


if __name__ == "__main__":
    main()
