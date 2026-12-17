from block import Block

class Grid:
    _blocks: list[Block]

    def __init__(self, blocks: list[Block]):
        self._blocks = blocks