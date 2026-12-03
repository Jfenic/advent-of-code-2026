# Advent of Code 2026

Soluciones y práctica de código para [Advent of Code 2026](https://adventofcode.com/2026) en Python (sin dependencias externas).

## Estructura

```text
advent-of-code-2026/
├── days/
│   └── day_01/
│       ├── example.txt       # Caso de ejemplo del enunciado
│       ├── input.txt         # Input personal (ignorado por Git)
│       ├── solution.py       # Parseo y soluciones (part1 / part2)
│       └── test_solution.py  # Pruebas unitarias con unittest
├── scripts/
│   └── new_day.py            # Generador de estructura para nuevos días
├── templates/
│   └── day/                  # Plantilla base para cada día
├── .gitignore
└── README.md
```

## Uso

### Crear un nuevo día

```bash
python3 scripts/new_day.py 2
```

Esto genera `days/day_02/` a partir de `templates/day/` junto con un archivo `input.txt` vacío.

### Ejecutar una solución

Pega tu input en `days/day_01/input.txt` y ejecuta:

```bash
python3 days/day_01/solution.py
```

### Ejecutar las pruebas

Pega el caso de ejemplo en `days/day_01/example.txt`, ajusta los valores esperados en `days/day_01/test_solution.py` y ejecuta:

```bash
python3 days/day_01/test_solution.py
```

## Convenciones

- **Aislamiento por día:** cada día es autónomo y usa únicamente la librería estándar de Python.
- **Inputs privados:** los archivos `input.txt` están excluidos en `.gitignore` siguiendo las recomendaciones de Advent of Code.
- **Separación de responsabilidades:** `parse()` transforma el texto crudo; `part1()` y `part2()` resuelven cada parte de forma pura para facilitar las pruebas.

## Progreso

| Día | Parte 1 | Parte 2 | Solución |
| --- | :---: | :---: | --- |
| 01 | - | - | [day_01](days/day_01/solution.py) |
| 02 | - | - | - |
| 03 | - | - | - |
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
