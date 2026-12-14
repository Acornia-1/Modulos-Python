#!/usr/bin/env python3

import sys
import typing as ty


def create_text(filename: str) -> None:
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")
    try:
        stream: ty.IO[str] = open(filename, "r")
        content: str = stream.read()
        stream.close()
        print("---\n")
        print(content)
        print("\n---")
        print(f"File '{filename}' closed.")
    except OSError as error:
        print("[STDERR] Error opening file "
              f"'{filename}': {error}", file=sys.stderr)
        return

    new_content: str = modify_text(content)
    print("Transform data:")
    print(new_content)

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    new_file: str = sys.stdin.readline().rstrip("\n")
    if new_file == "":
        print("Data not saved")
        return

    print(f"Saving data to '{new_file}'")
    try:
        new_stream: ty.IO[str] = open(new_file, "w")
        new_stream.write(new_content)
        new_stream.close()
        print(f"Data saved in file '{new_file}'.")
    except OSError as error:
        print("[STDERR] Error opening file "
              f"'{new_file}': {error}", file=sys.stderr)
        return


def modify_text(content: str) -> str:
    lines: list[str] = content.splitlines()
    modified: list[str] = [f"{line}#" for line in lines]
    return "\n".join(modified)


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return
    create_text(sys.argv[1])


if __name__ == "__main__":
    main()
