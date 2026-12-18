from copy import deepcopy
from grid import Grid

class GeneticAlgorithm:
    def _generate_grids(self, base_grid: Grid, n: int):
        res = []

        for _ in range(n):
            new_grid = deepcopy(base_grid)
            new_grid.fill_empty_tiles_randomly()
            
            res.append(new_grid)
            print(str(new_grid))

        return res

    def run(self, grid_to_solve: Grid, n: int):
        grids = self._generate_grids(grid_to_solve, n)