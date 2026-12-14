#!/usr/bin/env python3

import sys
import os
import site


def is_virtual_env() -> bool:
    if sys.prefix != sys.base_prefix:
        return True
    else:
        return False


def show_global_info() -> None:
    print("LABORATORY STATUS: You are working in the open")
    print(f"\nCurrent Python: {sys.executable}")
    print("Virtual Environment: None detected")
    print("\nWARNING: You are in the global environment!")
    print("Every reagent you install here leaks into the whole system.")
    print("\nTo seal the laboratory, run:")
    print("python3 -m venv lab_env")
    print("source lab_env/bin/activate # On Unix")
    print("lab_env\\Scripts\\activate # On Windows")
    print("\nThen run this program again.")


def show_venv_info() -> None:
    print("LABORATORY STATUS: The laboratory is sealed")
    print(f"\nCurrent Python: {sys.executable}")
    env_name: str = os.path.basename(sys.prefix)
    print(f"Virtual Environment: {env_name}")
    env_path: str = os.path.abspath(sys.prefix)
    print(f"Environment path: {env_path}")
    print("\nSUCCESS: You are working in an isolated environment!")
    print("Safe to install reagents without affecting",
          "\nthe global system.")
    reg_path: str = site.getsitepackages()[0]
    print(f"\nReagent installation path:\n{reg_path}")


def main() -> None:
    if is_virtual_env():
        show_venv_info()
    else:
        show_global_info()


if __name__ == "__main__":
    main()
