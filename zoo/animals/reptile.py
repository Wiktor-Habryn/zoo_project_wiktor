from .animal import Animal

class Reptile(Animal):
    def __init__(self, name: str, age: int, is_venomous: bool = False):
        super().__init__(name, age)
        self._is_venomous = is_venomous

    @property
    def is_venomous(self):
        return self._is_venomous

    def bask(self):
        return f"{self.name} is sunbathing on a rock."

    def make_sound(self):
        return "Hiss..."