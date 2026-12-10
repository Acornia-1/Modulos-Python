#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float = 0.8) -> None:
        self.name: str = name
        self.height: float = height
        self._age: int = age
        self.growth_rate: float = growth_rate

    def grow(self) -> None:
        self.height = round(self.height + self.growth_rate, 1)

    def age(self) -> None:
        self._age += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self._age} days old")


def ft_plant_growth() -> None:
    rose: Plant = Plant("Rose", 25.0, 30)
    start_height: float = rose.height

    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()
    weekly_growth: float = round(rose.height - start_height, 1)
    print(f"Growth this week: {weekly_growth}cm")


if __name__ == "__main__":
    ft_plant_growth()
