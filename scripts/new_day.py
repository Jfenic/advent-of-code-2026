#!/usr/bin/env python3
"""Create the base directory structure for a new Advent of Code day."""

from pathlib import Path
import shutil
import sys


ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_DIR = ROOT / "templates" / "day"
DAYS_DIR = ROOT / "days"


def create_day(day: int) -> Path:
    if not 1 <= day <= 25:
        raise ValueError("Day number must be between 1 and 25.")

    target_dir = DAYS_DIR / f"day_{day:02d}"
    if target_dir.exists():
        raise FileExistsError(f"Directory already exists: {target_dir}")

    DAYS_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copytree(TEMPLATE_DIR, target_dir)
    (target_dir / "input.txt").touch()
    return target_dir


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/new_day.py <day>", file=sys.stderr)
        return 1

    try:
        day = int(sys.argv[1])
        target = create_day(day)
    except (ValueError, FileExistsError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Day {day:02d} created at {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
