#!/usr/bin/env python3

import random as rd
import typing as ty


def gen_event() -> ty.Generator[tuple[str, str], None, None]:
    players: list[str] = ["alice", "bob", "dylan", "charlie"]
    actions: list[str] = ["run", "eat", "sleep", "grab", "move",
                          "climb", "swim", "use", "release"]
    while True:
        rnd_player: str = rd.choice(players)
        rnd_action: str = rd.choice(actions)
        yield (rnd_player, rnd_action)


def consume_event(
        events: list[tuple[str, str]],
        ) -> ty.Generator[tuple[str, str], None, None]:
    while events:
        idx: int = rd.randrange(len(events))
        event: tuple[str, str] = events.pop(idx)
        yield event


def main() -> None:
    print("=== Game Data Stream Processor ===")
    stream: ty.Generator[tuple[str, str], None, None] = gen_event()
    for i in range(1000):
        player, action = next(stream)
        print(f"Event {i}: Player {player} did action {action}")

    event_list: list[tuple[str, str]] = []
    for _ in range(10):
        event_list.append(next(stream))
    print(f"Built list of 10 events: {event_list}")

    for event in consume_event(event_list):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {event_list}")


if __name__ == "__main__":
    main()
