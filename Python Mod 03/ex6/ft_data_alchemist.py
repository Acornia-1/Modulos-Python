#!/usr/bin/env python3

import random as rd


def get_capitalized_players(players: list[str]) -> list[str]:
    return [player.capitalize() for player in players]


def filter_capitalized_players(players: list[str]) -> list[str]:
    return [player for player in players if player.istitle()]


def generate_scores(players: list[str]) -> dict[str, int]:
    return {player: rd.randint(0, 1000) for player in players}


def filter_high_scores(scores: dict[str, int],
                       average: float) -> dict[str, int]:
    return {player: score for player,
            score in scores.items() if score > average}


def main() -> None:
    print("=== Game Data Alchemist ===")
    players: list[str] = [
        "Alice", "bob", "Charlie", "dylan", "Emma",
        "Gregory", "john", "kevin", "Liam",
    ]
    print(f"Initial list of players: {players}")

    all_capitalized: list[str] = get_capitalized_players(players)
    print(f"New list with all names capitalized: {all_capitalized}")

    only_capitalized: list[str] = filter_capitalized_players(players)
    print(f"New list of capitalized names only: {only_capitalized}")

    scores: dict[str, int] = generate_scores(all_capitalized)
    print(f"Score dict: {scores}")

    average: float = round(sum(scores.values()) / len(scores), 2)
    print(f"Score average is {average}")

    high_scores: dict[str, int] = filter_high_scores(scores, average)
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
