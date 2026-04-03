from .mammal import Mammal

class Lion(Mammal):
    def __init__(self, animal_id: int, name: str, age: int, health: int = 100):
        # Przekazujemy ID i resztę do Mammal, a on do Animal
        super().__init__(animal_id, name, age, health, fur_color="Golden")

    def make_sound(self):
        return "Roar"