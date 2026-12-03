from dis import hasjabs
from pathlib import Path
from socket import PACKET_HOST
import time


def read_input(filename: str = "input.txt") -> str:
    path = Path(__file__).parent / filename
    return path.read_text(encoding="utf-8").strip("\n")


def parse(raw: str):
    return raw.splitlines()


def part1(data):
    map_l: dict[str, int] = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }
    sum: int = 0
    current_pos: int = 0
    MAX_VALUE: int = 6
    for i in "".join(data):
        dif: int = map_l[i] - current_pos
        if dif > 0:
            sum += dif
            current_pos = current_pos + dif
        else:
            sum += map_l[i] + (MAX_VALUE - current_pos)
            current_pos = map_l[i]
    return sum


def part2(data):

    map_l: dict[str, int] = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }
    map_or: dict[str, int] = {
        "r": 0,
        "o": 5,
        "y": 4,
        "g": 3,
        "b": 2,
        "v": 1,
    }
    print(data)
    data = "".join(sorted(data[0], key=map_or.get))
    print(data)
    sum: int = 0
    current_pos: int = 0
    MAX_VALUE: int = 6
    for i in "".join(data):
        dif: int = map_l[i] - current_pos
        if dif > 0:
            sum += dif
            current_pos = current_pos + dif
        else:
            sum += map_l[i] + (MAX_VALUE - current_pos)
            current_pos = map_l[i]
    return sum


def main() -> None:
    raw = read_input()
    data = parse(raw)

    for label, fn in (("Part 1", part1), ("Part 2", part2)):
        start = time.perf_counter()
        try:
            result = fn(data)
            elapsed_ms = (time.perf_counter() - start) * 1000
            print(f"{label}: {result} ({elapsed_ms:.2f} ms)")
        except NotImplementedError:
            print(f"{label}: pending")


if __name__ == "__main__":
    main()
