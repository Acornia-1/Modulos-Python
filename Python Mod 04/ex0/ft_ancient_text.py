#!/usr/bin/env python3

import sys
from typing import Any


def recover_text(filename: str) -> None:
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")
    try:
        stream: Any = open(filename, "r")
        content: str = stream.read()
        stream.close()
        print("---\n")
        print(content)
        print("\n---")
        print(f"File '{filename}' closed")
    except OSError as error:
        print(f"Error opening file '{filename}': {error}")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return
    recover_text(sys.argv[1])


if __name__ == "__main__":
    main()
