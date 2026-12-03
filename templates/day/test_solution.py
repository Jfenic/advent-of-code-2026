from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).parent))

from solution import parse, part1, part2


class TestSolution(unittest.TestCase):
    def setUp(self) -> None:
        raw = (Path(__file__).parent / "example.txt").read_text(encoding="utf-8").strip("\n")
        self.data = parse(raw)

    def test_part1(self) -> None:
        self.skipTest("Pendiente de implementar")
        # self.assertEqual(part1(self.data), 0)

    def test_part2(self) -> None:
        self.skipTest("Pendiente de implementar")
        # self.assertEqual(part2(self.data), 0)


if __name__ == "__main__":
    unittest.main()
