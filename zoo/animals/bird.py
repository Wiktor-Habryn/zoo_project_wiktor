from .animal import Animal

class Bird(Animal):
    def __init__(self, name: str, age: int, wingspan: float):
        super().__init__(name, age)
        self._wingspan = wingspan

    @property
    def wingspan(self):
        return self._wingspan

    def fly(self):
        return f"{self.name} is flying with a wingspan of {self._wingspan}m."

    def make_sound(self):
        return "Typical bird sound"