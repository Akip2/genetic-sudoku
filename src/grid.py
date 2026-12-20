from block import Block

class Grid:
    _fitness: float
    _blocks: list[Block]

    def __init__(self, blocks: list[Block]):
        self._blocks = blocks

    def fill_empty_tiles_randomly(self):
        for block in self._blocks:
            block.fill_empty_tiles_randomly()

    def get_row(self, row_index: int):
        block_start_index = (row_index // 3) * 3
        block_row_index = row_index % 3

        res = []
        for i in range(3):
            block = self._blocks[block_start_index + i]
            res += block.get_row(block_row_index)

        return res

    def get_column(self, column_index: int):
        block_start_index = (column_index // 3)
        block_column_index = column_index % 3

        res = []
        for i in range(3):
            block = self._blocks[block_start_index + (i * 3)]
            res += block.get_column(block_column_index)

        return res

    def get_column_conflicts(self):
        duplicates = []

        for i in range(9):
            column = self.get_column(i)
            values = {}

            for j, tile in enumerate(column):
                value = tile.get_value()
                if value not in values:
                    values[value] = []

                values[value].append((j, i))

            for coords in values.values():
                if len(coords) > 1:
                    duplicates.append(coords)

        return duplicates

    def get_row_conflicts(self):
        duplicates = []

        for i in range(9):
            row = self.get_row(i)
            values = {}

            for j, tile in enumerate(row):
                value = tile.get_value()
                if value not in values:
                    values[value] = []

                values[value].append((i, j))

            for coords in values.values():
                if len(coords) > 1:
                    duplicates.append(coords)

        return duplicates

    def get_column_repetitions_nb(self):
        res = 0

        for i in range(9):
            tiles = self.get_column(i)
            values = []
            for tile in tiles:
                values.append(tile.get_value())

            no_repetitions = set(values)

            res += 9 - len(no_repetitions)

        return res
    
    def get_row_repetitions_nb(self):
        res = 0

        for i in range(9):
            tiles = self.get_row(i)
            values = []
            for tile in tiles:
                values.append(tile.get_value())

            no_repetitions = set(values)

            res += 9 - len(no_repetitions)

        return res

    def set_fitness(self, fitness: float):
        self._fitness = fitness

    def get_fitness(self):
        return self._fitness

    def get_block(self, block_index: int):
        return self._blocks[block_index]

    def __str__(self):
        res = ""
        for i in range(9):
            res += ", ".join(str(tile) for tile in self.get_row(i)) + "\n"

        return res
