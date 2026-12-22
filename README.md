# Genetic Sudoku

A 9 × 9 Sudoku solver that searches for a solution using a genetic algorithm.
The starting grid and its clues are defined directly in `src/main.py`.

## Requirements

- Python 3.9 or later
- No external dependencies; the project uses only the Python standard library.

## Run the solver

From the repository root, run:

```powershell
cd src
python -m main
```

The program displays the starting grid, search progress (average and best
fitness), and the resulting grid. Fitness is the negative number of repeated
values in rows and columns: a fitness of `0` represents a valid solution.

## How it works

1. Empty cells in each 3 × 3 block are filled at random with the missing digits,
   so each block contains the digits 1 through 9.
2. Parent grids are selected by tournament selection and combined by exchanging
   blocks.
3. A mutation swaps two non-fixed cells within the same block.
4. New grids are evaluated, and the best are retained until a fitness of `0`
   is found.

The search is randomized and has no iteration limit, so its runtime varies
depending on the grid and random choices.

## Customization

Edit the clues in `src/main.py`:

- `FixedTile(n)` defines a fixed cell containing `n`.
- `EmptyTile()` defines a cell to be solved.

The algorithm parameters are also configured in that file:

- `initial_population_size`: number of grids generated initially.
- `max_population_size`: maximum number of grids retained.
- `tournament_size`: number of candidate grids compared during selection.

## Project structure

```text
src/
├── main.py                     # Starting grid and entry point
├── genetic_algorithm.py        # Genetic search
├── genetic_algorithm_options.py
├── grid.py                     # 9 × 9 grid and conflict calculations
├── block.py                    # 3 × 3 blocks
├── tile.py                     # Base cell class
├── empty_tile.py               # Cells to be filled
├── fixed_tile.py               # Immutable clues
└── sorted_grid_list.py         # Population sorted by fitness
```
