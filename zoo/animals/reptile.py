from .animal import Animal

class Reptile(Animal):
    def __init__(self, animal_id: int, name: str, age: int, health: int = 100, is_venomous: bool = False):
        super().__init__(animal_id, name, age, health)
        self._is_venomous = is_venomous

    def bask(self):
        return f"{self.name} is sunbathing to warm up."

    def make_sound(self):
        return "Hiss"