from pathlib import Path
import time


def read_input(filename: str = "input.txt") -> str:
    path = Path(__file__).parent / filename
    return path.read_text(encoding="utf-8").strip("\n")


def parse(raw: str):
    return raw.splitlines()


def part1(data):
    raise NotImplementedError


def part2(data):
    raise NotImplementedError


def main() -> None:
    raw = read_input()
    data = parse(raw)

    for label, fn in (("Parte 1", part1), ("Parte 2", part2)):
        start = time.perf_counter()
        try:
            result = fn(data)
            elapsed_ms = (time.perf_counter() - start) * 1000
            print(f"{label}: {result} ({elapsed_ms:.2f} ms)")
        except NotImplementedError:
            print(f"{label}: pendiente")


if __name__ == "__main__":
    main()
