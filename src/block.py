import random
from tile import Tile

class Block:
    _tiles: list[Tile]

    def __init__(self, tiles: list[Tile] = []):
        self._tiles = tiles

    def get_row(self, line_index: int):
        start = line_index * 3
        end = start + 3

        return self._tiles[start:end]

    def get_column(self, column_index: int):
        res = []

        for i in range(column_index, len(self._tiles), 3):
            res.append(self._tiles[i])

        return res

    def _get_missing_values(self):
        values = [1,2,3,4,5,6,7,8,9]

        for tile in self._tiles:
            if(not tile.is_empty()):
                values.remove(tile.get_value())

        return values

    def fill_empty_tiles_randomly(self):
        missing_values = self._get_missing_values()

        for tile in self._tiles:
            if(tile.is_empty()):
                random_index = random.randint(0, len(missing_values) - 1)
                value = missing_values.pop(random_index)

                tile.set_value(value)

    def switch_tile_randomly(self, tile_index: int):
        tile_to_switch = self._tiles[tile_index]

        candidates = [
            tile for i, tile in enumerate(self._tiles)
            if i != tile_index and not tile.is_fixed()
        ]

        if not candidates:
            return

        random_tile = random.choice(candidates)

        tile_value = tile_to_switch.get_value()

        tile_to_switch.set_value(random_tile.get_value())
        random_tile.set_value(tile_value)