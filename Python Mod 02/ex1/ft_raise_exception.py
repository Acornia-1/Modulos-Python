#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    temp: int = int(temp_str)
    if temp < 0:
        raise ValueError(f"{temp} is too cold for plants (min 0ºC)")
    if temp > 40:
        raise ValueError(f"{temp} is too hot for plants (max 40ºC)")
    return temp


def run_test(raw_value: str) -> None:
    print(f"\nInput data is '{raw_value}'")
    try:
        temp: int = input_temperature(raw_value)
        print(f"Temperature is now {temp}ºC")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}")


def test_temperature() -> None:
    print("=== Garden temperature ===")
    run_test("25")
    run_test("abc")
    run_test("100")
    run_test("-40")
    print("\nAll tests completed - program didn't crash")


if __name__ == "__main__":
    test_temperature()
