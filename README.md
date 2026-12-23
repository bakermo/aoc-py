# Advent of Code in Python

This repository contains my solutions to [Advent of Code](https://adventofcode.com/) puzzles as I learn Python.

The solutions are organized by event year and day. They are a personal learning log, so the code may vary in style and approach from puzzle to puzzle; some solutions are straightforward, while others document experiments, optimizations, or debugging ideas.

> Advent of Code puzzle inputs are unique to each participant. Inputs are intentionally excluded from version control, except for the small placeholder under `template/`.

## Repository layout

```text
aoc-py/
├── scaffolder.py          # Creates puzzle directories and starter files
├── template/
│   ├── solution.py        # Starter code copied into new puzzle folders
│   └── input.txt          # Template input placeholder
├── aoc_py_utils/
│   ├── __init__.py
│   └── utils.py           # Shared grids, directions, timers, and helpers
└── puzzles/
    └── <year>/
        └── <day>/
            ├── solution.py
            ├── sample.txt
            └── input.txt
```

Puzzle folders use two-digit day names, such as `puzzles/2025/12/`.

## Requirements

- Python 3.11 or newer
- A terminal
- Puzzle input files saved as `input.txt` in the relevant puzzle directory

Most solutions use only the Python standard library. Some puzzles may also use optional third-party packages. The repository currently contains solutions using Z3; install it only if you work on those solutions:

```bash
python -m pip install z3-solver
```

## Running a solution

Run a solution from its puzzle directory. This matters because the scripts load `sample.txt` or `input.txt` by relative path.

```bash
cd puzzles/2025/12
python solution.py
```

The template and individual solutions have an `is_test` setting near the bottom of `solution.py`:

```python
is_test = True
```

- Set `is_test = True` to run against `sample.txt`.
- Set `is_test = False` to run against `input.txt`.

Solutions decorated with `@utils.aoctimer("Part 1")` print the result and elapsed time. The VS Code launch configuration also runs the current file with its containing directory as the working directory.

## Creating a puzzle

The scaffolder copies `template/solution.py` into a puzzle directory and creates empty `input.txt` and `sample.txt` files. Existing files are never overwritten.

Run it from the repository root.

### Create one day

```bash
python scaffolder.py --year 2025 --day 12
```

The short options are also available:

```bash
python scaffolder.py -y 2025 -d 12
```

This creates:

```text
puzzles/2025/12/solution.py
puzzles/2025/12/input.txt
puzzles/2025/12/sample.txt
```

### Create every day in a year

```bash
python scaffolder.py --year 2025
```

The scaffolder chooses the valid day count for that year:

- 2015 through 2024: 25 days
- 2025 and 2026: 12 days

The 2026 event is also a 12-puzzle event.

This behavior supports the original Advent of Code format as well as the newer 12-puzzle format.

### Create all supported years

```bash
python scaffolder.py --all
```

The `--all` option creates years 2015 through 2026. It intentionally does not include arbitrary future years.

### Preview scaffold changes

Use simulation mode to print the directories and files that would be created without writing anything:

```bash
python scaffolder.py --year 2026 --day 1 --sim
```

## Shared utilities

`aoc_py_utils/utils.py` provides helpers that are reused across solutions:

- `aoctimer` for timing and reporting a puzzle part
- `Position` and `Direction` types
- Grid creation and grid transformations
- Boundary, neighbor, rotation, diagonal, and cross helpers
- Colored grid output and ANSI color constants

The template adds both `../` and `../../../` to `sys.path` so it can import the repository-level `aoc_py_utils` package when the script is run from a puzzle folder.

## Puzzle workflow

1. Scaffold the day.
2. Add the example input from the puzzle page to `sample.txt`.
3. Implement the solution in `solution.py`.
4. Use `is_test = True` while developing against the example.
5. Add your personal input to `input.txt`.
6. Switch `is_test = False` and run the solution.

Puzzle descriptions and personal input belong on [Advent of Code](https://adventofcode.com/); this repository contains the implementations used to explore and solve them.
