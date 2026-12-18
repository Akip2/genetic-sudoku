from block import Block

class Grid:
    _blocks: list[Block]

    def __init__(self, blocks: list[Block]):
        self._blocks = blocks

    def fill_empty_tiles_randomly(self):
        for block in self._blocks:
            block.fill_empty_tiles_randomly()

    def __str__(self):
        res = ""
        for i in range(0, len(self._blocks), 3):
            for j in range(3):
                row = []
                for k in range(3):
                    row += self._blocks[i + k].getRow(j)

                res += ", ".join(str(tile) for tile in row) + "\n"

        return res
