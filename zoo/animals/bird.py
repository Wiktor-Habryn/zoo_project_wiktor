from .animal import Animal

class Bird(Animal):
    def __init__(self, animal_id: int, name: str, age: int, wingspan: float, health: int = 100):
        super().__init__(animal_id, name, age, health)
        self._wingspan = wingspan
        self._can_fly = True

    def fly(self):
        return f"{self.name} is soaring with {self._wingspan}m wingspan."

    def make_sound(self):
        return "Chirp"