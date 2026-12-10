#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def run_test(raw_value: str) -> None:
    print(f"\nInput data is '{raw_value}'")
    try:
        temp: int = input_temperature(raw_value)
        print(f"Temperature is now {temp}ºC")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    run_test("25")
    run_test("abc")
    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
