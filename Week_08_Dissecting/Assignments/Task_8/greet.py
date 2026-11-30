import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="Print a greeting for a name.")
    parser.add_argument("name", help="name to greet")
    args = parser.parse_args()
    print(f"Hello, {args.name}!")


if __name__ == "__main__":
    main()
