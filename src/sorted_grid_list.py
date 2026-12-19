from grid import Grid

class SortedGridList:
    _grids: list[Grid]

    def __init__(self):
        self._grids = []

    def add(self, grid: Grid):
        i = 0
        can_place = False

        while (i < len(self._grids)) and (not can_place):
            fitness = self._grids[i].get_fitness()

            if(grid.get_fitness() > fitness):
                can_place = True
            else:
                i += 1

        if can_place:
            self._grids.insert(i, grid)
        else:
            self._grids.append(grid)

    def get_avg_fitness(self):
        sum_fitness = 0

        for grid in self._grids:
            sum_fitness += grid.get_fitness()

        return sum_fitness / len(self._grids)

    def __getitem__(self, index):
        return self._grids[index]

    def __len__(self):
        return len(self._grids)

    def __iter__(self):
        return iter(self._grids)