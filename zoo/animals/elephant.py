from .mammal import Mammal

class Elephant(Mammal):
    def __init__(self, animal_id: int, name: str, age: int, health: int = 100):
        super().__init__(animal_id, name, age, health, fur_color="Gray")

    def make_sound(self):
        return "Trumpet"