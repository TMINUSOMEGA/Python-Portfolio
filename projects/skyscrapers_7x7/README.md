# 7×7 Skyscrapers Solver

A Python solution to a 7×7 Skyscrapers visibility puzzle. Each row and column contains heights 1 through 7; edge clues give the visible-height count when looking inward.

## Approach

- Generate the 7! possible line permutations and group them by visibility count.
- Filter each row and column using both edge clues.
- Propagate candidates between rows and columns until cells cannot be narrowed further.
- Use minimum-remaining-values backtracking when propagation leaves multiple candidates.

Source file: WorkbenchPython/codewars.py. This is a personal challenge solution, not an original puzzle specification. It uses only Python's standard library.

## Run

From the repository root:

    python -m unittest discover -s projects

The test creates a cyclic Latin-square fixture, derives edge clues, and checks the returned grid against the clues and row/column constraints.

## Documentation

- [Python itertools](https://docs.python.org/3/library/itertools.html)
- [Python built-in types](https://docs.python.org/3/library/stdtypes.html)
