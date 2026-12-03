#!/usr/bin/env python3
"""Crea la estructura base para un nuevo día de Advent of Code."""

from pathlib import Path
import shutil
import sys


ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_DIR = ROOT / "templates" / "day"
DAYS_DIR = ROOT / "days"


def create_day(day: int) -> Path:
    if not 1 <= day <= 25:
        raise ValueError("El número de día debe estar entre 1 y 25.")

    target_dir = DAYS_DIR / f"day_{day:02d}"
    if target_dir.exists():
        raise FileExistsError(f"El directorio ya existe: {target_dir}")

    DAYS_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copytree(TEMPLATE_DIR, target_dir)
    (target_dir / "input.txt").touch()
    return target_dir


def main() -> int:
    if len(sys.argv) != 2:
        print("Uso: python3 scripts/new_day.py <día>", file=sys.stderr)
        return 1

    try:
        day = int(sys.argv[1])
        target = create_day(day)
    except (ValueError, FileExistsError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Día {day:02d} creado en {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
