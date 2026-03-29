from .bird import Bird

class Eagle(Bird):
    def __init__(self, name: str, age: int, wingspan: float = 2.0):
        super().__init__(name, age, wingspan)

    def make_sound(self):
        return "Screech! 🦅"