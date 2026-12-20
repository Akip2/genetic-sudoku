from genetic_algorithm import GeneticAlgorithm
from genetic_algorithm_options import GeneticAlgorithmOptions
from grid import Grid
from block import Block
from empty_tile import EmptyTile
from fixed_tile import FixedTile

blocks = [
    # line 1
    Block([
        EmptyTile(), EmptyTile(), EmptyTile(),
        EmptyTile(), EmptyTile(), EmptyTile(),
        FixedTile(2), FixedTile(4), FixedTile(5)
    ]),

    Block([
        EmptyTile(), FixedTile(9), EmptyTile(),
        EmptyTile(), EmptyTile(), FixedTile(2),
        EmptyTile(), EmptyTile(), EmptyTile()
    ]),

    Block([
        EmptyTile(), EmptyTile(), FixedTile(5),
        EmptyTile(), FixedTile(7), EmptyTile(),
        EmptyTile(), EmptyTile(), EmptyTile()
    ]),

    # line 2
    Block([
        EmptyTile(), EmptyTile(), FixedTile(8),
        FixedTile(7), EmptyTile(), FixedTile(9),
        EmptyTile(), EmptyTile(), EmptyTile()
    ]),

    Block([
        EmptyTile(), FixedTile(2), FixedTile(7),
        EmptyTile(), EmptyTile(), EmptyTile(),
        FixedTile(1), FixedTile(6), EmptyTile()
    ]),

    Block([
        EmptyTile(), EmptyTile(), EmptyTile(),
        FixedTile(4), EmptyTile(), EmptyTile(),
        FixedTile(8), EmptyTile(), EmptyTile()
    ]),

    # line 3
    Block([
        EmptyTile(), EmptyTile(), EmptyTile(),
        FixedTile(3), FixedTile(9), EmptyTile(),
        FixedTile(6), EmptyTile(), EmptyTile()
    ]),

    Block([
        EmptyTile(), EmptyTile(), EmptyTile(),
        FixedTile(8), EmptyTile(), EmptyTile(),
        EmptyTile(), FixedTile(7), EmptyTile()
    ]),

    Block([
        FixedTile(5), FixedTile(1), FixedTile(9),
        EmptyTile(), EmptyTile(), EmptyTile(),
        EmptyTile(), EmptyTile(), EmptyTile()
    ])
]

base_grid = Grid(blocks)
print(str(base_grid))

options = GeneticAlgorithmOptions(
    initial_population_size=50,
    max_population_size=100,
    tournament_size=5
)

algo = GeneticAlgorithm(options)
algo.run(base_grid, 500)