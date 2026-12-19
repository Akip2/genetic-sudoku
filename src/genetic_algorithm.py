from copy import deepcopy
from grid import Grid
from sorted_grid_list import SortedGridList

class GeneticAlgorithm:
    def _generate_grids(self, base_grid: Grid, n: int):
        res = SortedGridList()

        for _ in range(n):
            new_grid = deepcopy(base_grid)
            new_grid.fill_empty_tiles_randomly()

            fitness_score = self._fitness(new_grid)
            new_grid.set_fitness(fitness_score)
            
            res.add(new_grid)

        return res

    def _fitness(self, grid: Grid):
        return -(grid.get_column_repetitions_nb() + grid.get_row_repetitions_nb())

    def run(self, grid_to_solve: Grid, n: int):
        sorted_grids = self._generate_grids(grid_to_solve, n)
        print(sorted_grids.get_avg_fitness())