#!/usr/bin/env python3

import random


ALL_ACHIEVEMENTS: list[str] = [
    "Crafting Genius", "World Savior", "Master Explorer",
    "Collector Supreme", "Untouchable", "Boss Slayer", "Strategist",
    "Speed Runner", "Survivor", "Treasure Hunter", "Unstoppable",
    "Hidden Path Finder", "First Steps", "Sharp Mind"
]


def gen_player_achievements() -> set[str]:
    count: int = random.randint(5, 9)
    return set(random.sample(ALL_ACHIEVEMENTS, count))


def print_players(players: list[tuple[str, set[str]]]) -> None:
    for name, achievements in players:
        print(f"Player {name}: {achievements}")


def print_general_stats(players: list[tuple[str, set[str]]]) -> None:
    distinct: set[str] = set()
    common: set[str] = players[0][1]
    for _, achievements in players:
        distinct = distinct.union(achievements)
        common = common.intersection(achievements)
    print(f"\nAll distinct achievements: {distinct}")
    print(f"Common achievements: {common}")


def print_exclusive(players: list[tuple[str, set[str]]]) -> None:
    print()
    for name, achievements in players:
        others: set[str] = set()
        for other_name, other_achievements in players:
            if other_name != name:
                others = others.union(other_achievements)
        print(f"Only {name} has: {achievements.difference(others)}")


def print_missing(players: list[tuple[str, set[str]]]) -> None:
    print()
    all_set: set[str] = set(ALL_ACHIEVEMENTS)
    for name, achievements in players:
        print(f"{name} is missing: {all_set.difference(achievements)}")


def main() -> None:
    print("=== Achievement Tracker System ===")
    players: list[tuple[str, set[str]]] = [
        ("Alice", gen_player_achievements()),
        ("Bob", gen_player_achievements()),
        ("Charlie", gen_player_achievements()),
        ("Dylan", gen_player_achievements()),
    ]
    print_players(players)
    print_general_stats(players)
    print_exclusive(players)
    print_missing(players)


if __name__ == "__main__":
    main()
