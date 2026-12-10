#!/usr/bin/env python3

class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)
        self.message: str = message


class PlantError(GardenError):
    def __init__(self, message: str = "The tomato plant is wilting!") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Not enough water in the tank!") -> None:
        super().__init__(message)


def checkplant(age: int) -> None:
    if age > 40:
        raise PlantError


def checkwater(water: int) -> None:
    if water <= 2:
        raise WaterError


def run_test() -> None:
    print("=== Custom Garden Errors Demo ===")

    print("\nTesting PlantError...")
    try:
        checkplant(41)
    except PlantError as error:
        print(f"Caught PlantError: {error}:")

    print("\nTesting WaterError...")
    try:
        checkwater(1)
    except WaterError as error:
        print(f"Caught WaterError: {error}:")

    print("\nTesting catching all garden errors...")
    try:
        checkplant(41)
    except GardenError as error:
        print(f"Caught PlantError: {error}")

    try:
        checkwater(1)
    except GardenError as error:
        print(f"Caught PlantError: {error}")

    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    run_test()
