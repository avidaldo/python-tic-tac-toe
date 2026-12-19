from enum import Enum

class Symbol(Enum):
    X = 'X'
    O = 'O'

    @property
    def opponent(self) -> "Symbol":
        return Symbol.O if self is Symbol.X else Symbol.X

    def __str__(self):
        return self.value