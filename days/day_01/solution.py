from pathlib import Path
import heapq
import time


def read_input(filename: str = "input.txt") -> str:
    path = Path(__file__).parent / filename
    return path.read_text(encoding="utf-8").strip("\n")


def parse(raw: str):
    return raw.splitlines()


def part1(data):
    frecu = {}
    for i in data:
        frecu[i] = frecu.get(i, 0) + 1

    heap_max = []
    for item_id, freq in frecu.items():
        if len(heap_max) < 3:
            heapq.heappush(heap_max, (freq, item_id))
        elif freq > heap_max[0][0]:
            heapq.heapreplace(heap_max, (freq, item_id))

    value = 1
    for _, item_id in heap_max:
        value *= int(item_id)
    return value


def part2(data):
    frecu = {}
    for i in data:
        frecu[i] = frecu.get(i, 0) + 1

    heap_max = []
    for item_id, freq in frecu.items():
        if len(heap_max) < 3:
            heapq.heappush(heap_max, (-freq, item_id))
        elif freq > heap_max[0][0]:
            heapq.heapreplace(heap_max, (-freq, item_id))

    value = 1
    for _, item_id in heap_max:
        value *= abs(int(item_id))
    return value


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
