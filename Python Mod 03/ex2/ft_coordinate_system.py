#!/usr/bin/env python3

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        raw_input: str = input(
            "Enter new coordinates as floats in format 'x,y,z':"
        )
        parts: list[str] = raw_input.split(",")
        if len(parts) != 3:
            print("Invalid syntax")
            continue

        coords: list[float] = []
        valid: bool = True
        for part in parts:
            clean_part: str = part.strip()
            try:
                coords.append(float(clean_part))
            except ValueError as error:
                print(f"Error on parameter '{clean_part}': {error}")
                valid = False
                break

        if valid:
            return (coords[0], coords[1], coords[2])


def ft_coordinate_system() -> None:
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    pos1: tuple[float, float, float] = get_player_pos()
    print(f"Got a first tuple: {pos1}")
    x1, y1, z1 = pos1
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")

    dist_center: float = math.sqrt((x1) ** 2 + (y1) ** 2 + (z1) ** 2)
    print(f"Distance to center: {round(dist_center, 4)}")

    print("\nGet a second set of coordinates")
    pos2: tuple[float, float, float] = get_player_pos()
    x2, y2, z2 = pos2

    dist_point: float = math.sqrt(
        (x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2
    )
    print("Distance between the 2 sets of"
          f"coordinates: {round(dist_point, 4)}")


if __name__ == "__main__":
    ft_coordinate_system()
