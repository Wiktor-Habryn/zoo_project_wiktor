from .mammal import Mammal

class Lion(Mammal):
    def __init__(self, name: str, age: int, mane_size: int = 5):
        # Lew to ssak, więc przekazujemy dane wyżej
        super().__init__(name, age, fur_color="Golden", has_fur=True)
        self._mane_size = mane_size

    def make_sound(self):
        return "Roar" # Bez wykrzyknika i lwa

    def __str__(self):
        return f"Lion: {self.name}, Age: {self.age}, Mane size: {self._mane_size}"