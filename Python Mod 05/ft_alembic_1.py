#!/usr/bin/env python3

import alchemy


def main() -> None:
    print("=== Alembic 1 ===")
    print("Accessing the alchemy module using 'import alchemy'")
    air = alchemy.create_air()
    print(f"Testing create_air: {air}")
    print("Now show that not all functions can be reached")
    print("This will raise an exception!")
    print("Testing the hidden create_earth: ", end="", flush=True)
    print(f"{getattr(alchemy, 'create_earth')()}")


if __name__ == "__main__":
    main()
