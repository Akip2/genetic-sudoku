import random
from tile import Tile

class Block:
    _tiles: list[Tile]

    def __init__(self, tiles: list[Tile] = []):
        self._tiles = tiles

    def getRow(self, line_index: int):
        start = line_index * 3
        end = start + 3

        return self._tiles[start:end]

    def getColumn(self, column_index: int):
        res = []

        for i in range(column_index, len(self._tiles), 3):
            res.append(self._tiles[i])

        return res

    def fill_empty_tiles_randomly(self):
        for tile in self._tiles:
            if(tile.is_empty()): tile.set_value(random.randint(1, 9))
    