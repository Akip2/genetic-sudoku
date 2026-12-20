import random
from copy import deepcopy
from genetic_algorithm_options import GeneticAlgorithmOptions
from grid import Grid
from sorted_grid_list import SortedGridList

class GeneticAlgorithm:
    _options: GeneticAlgorithmOptions

    def __init__(self, options: GeneticAlgorithmOptions):
        self._options = options

    def _generate_grids(self, base_grid: Grid):
        res = SortedGridList(self._options.max_population_size)

        for _ in range(self._options.initial_population_size):
            new_grid = deepcopy(base_grid)
            new_grid.fill_empty_tiles_randomly()

            fitness_score = self._fitness(new_grid)
            new_grid.set_fitness(fitness_score)
            
            res.add(new_grid)

        return res

    def _fitness(self, grid: Grid):
        return -(grid.get_column_repetitions_nb() + grid.get_row_repetitions_nb())

    def _select_grid_to_cross(self, grids: SortedGridList, tournament_size: int):
        contestants = random.sample(list(grids), tournament_size)
        return max(contestants, key=lambda x: x.get_fitness())

    def _cross(self, grid_one: Grid, grid_two: Grid):
        block_ids = [0, 1, 2, 3, 4, 5, 6, 7, 8]

        for i in range(5):
            random_index = random.randint(0, 8 - i)
            id = block_ids[random_index]
            block_ids.remove(id)

        if(random.randint(0, 1) > 0):
            dominant_grid = grid_one
            recessive_grid = grid_two
        else:
            dominant_grid = grid_two
            recessive_grid = grid_one

        blocks_one = []
        blocks_two = []
        for i in range(9):
            if(i in block_ids):
                blocks_one.append(recessive_grid.get_block(i))
                blocks_two.append(dominant_grid.get_block(i))
            else:
                blocks_one.append(dominant_grid.get_block(i))
                blocks_two.append(recessive_grid.get_block(i))

        return [Grid(deepcopy(blocks_one)), Grid(deepcopy(blocks_two))]

    def _mutate(self, grid: Grid):
        conflicts = grid.get_conflict_coords()
        if(len(conflicts) == 0):
            return

        coord = random.choice(list(conflicts))
        while grid.is_tile_fixed(coord):
            coord = random.choice(list(conflicts))

        block = grid.get_block_from_tile_coord(coord)
        tile_index = grid.get_tile_index_in_block(coord)
        block.switch_tile_randomly(tile_index)

    def run(self, grid_to_solve: Grid):
        sorted_grids = self._generate_grids(grid_to_solve)

        print("Base fitness:", sorted_grids.get_avg_fitness())

        i= 0
        found_solution = False
        while not found_solution:
            parent_one = self._select_grid_to_cross(sorted_grids, self._options.tournament_size)
            parent_two = self._select_grid_to_cross(sorted_grids, self._options.tournament_size)

            children = self._cross(parent_one, parent_two)
            for child in children:
                self._mutate(child)

                fitness = self._fitness(child)
                child.set_fitness(fitness)

                sorted_grids.add(child)

                if(fitness == 0):
                    found_solution = True

            print(
                f"-------------------------\n"
                f"Iteration {i}\n"
                f"avg fitness: {sorted_grids.get_avg_fitness()}\n"
                f"best fitness: {sorted_grids[0].get_fitness()}"
            )
            
            i += 1

        print(
            f"-------------------------\n"
            f"Best solution:\n"
            f"{sorted_grids[0]}"
        )