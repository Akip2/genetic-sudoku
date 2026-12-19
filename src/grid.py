from block import Block

class Grid:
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

    def __str__(self):
        res = ""
        for i in range(9):
            res += ", ".join(str(tile) for tile in self.get_row(i)) + "\n"

        return res
