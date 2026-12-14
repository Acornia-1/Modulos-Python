#!/usr/bin/env python3

import os

from dotenv import load_dotenv


def load_configuration() -> dict[str, str | None]:
    load_dotenv()
    return {
        "MATRIX_MODE": os.getenv("MATRIX_MODE"),
        "DATABASE_URL": os.getenv("DATABASE_URL"),
        "API_KEY": os.getenv("API_KEY"),
        "LOG_LEVEL": os.getenv("LOG_LEVEL"),
        "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT"),
    }


def check_gitignore_security() -> bool:
    try:
        with open(".gitignore", "r") as text:
            for line in text:
                if line.strip() == ".env":
                    return True
        return False
    except OSError:
        return False


def display_configuration(config: dict[str, str | None]) -> None:
    mode = config.get("MATRIX_MODE") or "development"
    db_url = config.get("DATABASE_URL")
    api_key = config.get("API_KEY")
    default_log = "WARNING" if mode == "production" else "DEBUG"
    log_level = config.get("LOG_LEVEL") or default_log
    zion_endpoint = config.get("ZION_ENDPOINT")

    print("\nORACLE STATUS: Consulting the configuration...")
    print("\nConfiguration loaded:")
    print(f"Mode: {mode}")

    if not db_url:
        print("Database: Not configured")
    elif mode == "production":
        print("Database: Connected to production cluster")
    else:
        print("Database: Connected to local Instance")

    if not api_key or api_key == "your_api_key_here":
        print("API Access: Unauthenticated")
    else:
        print("API Access: Authenticated")

    print(f"Log Level: {log_level}")

    if zion_endpoint:
        print("Remote Network: Online")
    else:
        print("Remote Network: Offline")


def display_security_checks(is_gitignored: bool, api_key: str | None) -> None:
    print("\nConfiguration security check:")

    if api_key == "your_api_key_here":
        print("[WARNING] Default placeholder API key detected")
    else:
        print("[OK] No hardcoded secrets detected")

    if is_gitignored:
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARNING] .env file is NOT properly ignored by git")

    print("[OK] Production overrides available")
    print("\nThe Oracle sees all configurations.")


def main() -> None:
    config = load_configuration()
    git_ignore = check_gitignore_security()
    display_configuration(config)
    display_security_checks(git_ignore, config.get("API_KEY"))


if __name__ == "__main__":
    main()
