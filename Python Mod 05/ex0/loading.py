#!/usr/bin/env python3

import importlib
from types import ModuleType
from typing import Optional


def get_package_version(package_name: str) -> Optional[str]:
    try:
        module: ModuleType = importlib.import_module(package_name)
        version: str = getattr(module, "__version__", "unknown")
        return version
    except ImportError:
        return None


def show_pip_vs_poetry() -> None:
    print("pip vs Poetry:")
    print(
        "requirements.txt declares what to install; pip resolves is at install time."
        "\npyproject.toml declares the same constraints, and Poetry pins the resolved"
        "\nversions in poetry.lock so every install is identical"
    )


def show_install_instructions() -> None:
    print(
        "MISSING REAGENTS: Some required packages are not installed."
        "\nTo install with pip:"
        "\n pip install -r ex0/requirements.txt"
        "\nTo install with Poetry:"
        "\n poetry install"
    )


def main() -> None:
    print(
        "REAGENT STATUS: Loading reagents..."
        "\nChecking dependencies:"
    )

    reagents: list[tuple[str, str]] = [
        ("pandas", "Data")
    ]


if __name__ == "__main__":
    main()
