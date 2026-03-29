from .mammal import Mammal

class Elephant(Mammal):
    def __init__(self, name: str, age: int, trunk_length: float = 1.5):
        super().__init__(name, age, fur_color="Gray", has_fur=False)
        self._trunk_length = trunk_length

    def make_sound(self):
        return "Trumpet! 🐘"