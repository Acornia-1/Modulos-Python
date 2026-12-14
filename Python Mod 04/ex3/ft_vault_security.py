#!/usr/bin/env python3

def secure_archive(filename: str, action: str = "read", content: str = "") -> tuple[True| False, str]:
    try:
        if action == "read":
            with open(filename, "r") as stream:
                return (True, stream.read())
        elif action == "write":
            with open(filename, "w") as stream:
                stream.write(content)
            return (True, "Content successfully written to file")
        return (False, f"Invalid action: '{action}'")
    except OSError as error:
        return (False, str(error))


def main() -> None:
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' to read form a nonexistent file:")
    print(secure_archive("/not/existing/file"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    result: tuple[bool, str] = secure_archive("ancient_fragment.txt")
    print(result)

    if result[0]:
        print("\nUsing 'secure_archive' to write previous content to new file:")
        print(secure_archive("new_vault.txt", "write", result[1]))


if __name__ == "__main__":
    main()
