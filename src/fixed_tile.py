from tile import Tile

class FixedTile(Tile):
    def __init__(self, value: int):
        super().__init__(value, True)