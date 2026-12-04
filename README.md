# Advent of Code 2026

Solutions and code practice for [Advent of Code 2026](https://adventofcode.com/2026) in Python (no external dependencies).

## Structure

```text
advent-of-code-2026/
├── days/
│   └── day_01/
│       ├── example.txt       # Example input from the problem statement
│       ├── input.txt         # Personal input (ignored by Git)
│       ├── solution.py       # Parsing and solutions (part1 / part2)
│       └── test_solution.py  # Unit tests with unittest
├── scripts/
│   └── new_day.py            # Scaffold generator for new days
├── templates/
│   └── day/                  # Base template for each day
├── .gitignore
└── README.md
```

## Usage

### Create a new day

```bash
python3 scripts/new_day.py 2
```

This generates `days/day_02/` from `templates/day/` along with an empty `input.txt` file.

### Run a solution

Paste your input into `days/day_01/input.txt` and run:

```bash
python3 days/day_01/solution.py
```

### Run tests

Paste the example case into `days/day_01/example.txt`, update the expected values in `days/day_01/test_solution.py`, and run:

```bash
python3 days/day_01/test_solution.py
```

## Conventions

- **Per-day isolation:** each day is self-contained and uses only the Python standard library.
- **Private inputs:** `input.txt` files are excluded in `.gitignore` following Advent of Code guidelines.
- **Separation of concerns:** `parse()` transforms the raw text; `part1()` and `part2()` solve each part purely to make testing easier.

## Progress

| Day | Part 1 | Part 2 | Solution |
| --- | :---: | :---: | --- |
| 01 | ✅ | ✅ | [day_01](days/day_01/solution.py) |
| 02 | ✅ | ✅ | [day_02](days/day_02/solution.py) |
| 03 | ✅ | ✅ | [day_03](days/day_03/solution.cpp) |
| 04 | - | - | - |
| 05 | - | - | - |
| 06 | - | - | - |
| 07 | - | - | - |
| 08 | - | - | - |
| 09 | - | - | - |
| 10 | - | - | - |
| 11 | - | - | - |
| 12 | - | - | - |
| 13 | - | - | - |
| 14 | - | - | - |
| 15 | - | - | - |
| 16 | - | - | - |
| 17 | - | - | - |
| 18 | - | - | - |
| 19 | - | - | - |
| 20 | - | - | - |
| 21 | - | - | - |
| 22 | - | - | - |
| 23 | - | - | - |
| 24 | - | - | - |
| 25 | - | - | - |
