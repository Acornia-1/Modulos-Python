#!/usr/bin/env python3

import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in args:
        parts: list[str] = arg.split(":")
        if len(parts) != 2 or not parts[0] or not parts[1]:
            print(f"Error invalid parameter '{arg}'")
            continue
        item: str = parts[0]
        qty_str: str = parts[1]
        if item in inventory:
            print(f"Redundant item '{item}' discarding")
            continue
        try:
            qty: int = int(qty_str)
        except ValueError as error:
            print(f"Quantity error for '{item}': {error}")
            continue
        if qty <= 0:
            print(f"Quantity error for '{item}': quantity must be positive")
            continue
        inventory[item] = qty
    return inventory


def print_statistics(inventory: dict[str, int]) -> None:
    items: list[str] = list(inventory.keys())
    total_qty: int = sum(inventory.values())
    print(f"Item list: {items}")
    print(f"Total quantity of the {len(inventory)} items: {total_qty}")
    for item, qty in inventory.items():
        percent: float = round((qty / total_qty) * 100, 1)
        print(f"Item {item} represents {percent}%")


def print_extremes(inventory: dict[str, int]) -> None:
    keys: list[str] = list(inventory.keys())
    most_item: str = keys[0]
    least_item: str = keys[0]
    for item, qty in inventory.items():
        if qty > inventory[most_item]:
            most_item = item
        if qty < inventory[least_item]:
            least_item = item

    print(
        f"Item most abundant: {most_item} "
        f"with quantity {inventory[most_item]}"
    )
    print(
        f"Item least abundant: {least_item} "
        f"with quantity {inventory[least_item]}"
    )


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = parse_inventory(sys.argv[1:])
    if not inventory:
        print("No valid items in inventory.")
        return
    print(f"Got inventory: {inventory}")
    print_statistics(inventory)
    print_extremes(inventory)
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
