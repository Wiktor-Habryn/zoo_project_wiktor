from .reptile import Reptile

class Crocodile(Reptile):
    def __init__(self, animal_id: int, name: str, age: int, health: int = 100):
        # Reptile też musi mieć w __init__ animal_id
        super().__init__(animal_id, name, age, health, is_venomous=False)

    def make_sound(self):
        return "Snap and Grunt"