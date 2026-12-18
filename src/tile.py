class Tile:
    _value: int
    _fixed: bool

    def __init__(self, value: int, fixed: bool):
        self._value = value
        self._fixed = fixed

    def get_value(self):
        return self._value

    def set_value(self, new_value: int):
        if(not self._fixed):
            self._value = new_value
    
    def turn_empty(self):
        self.set_value(-1)

    def is_fixed(self):
        return self._fixed

    def is_empty(self):
        return self._value == -1

    def __str__(self):
        return str(self._value) if(not self.is_empty()) else "_"