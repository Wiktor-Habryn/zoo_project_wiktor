from .animal import Animal

class Mammal(Animal):
    def __init__(self, name: str, age: int, fur_color: str = "Gray", has_fur: bool = True):
        # Przekazujemy name i age do klasy Animal (którą Bartek już napisał)
        super().__init__(name, age)
        self._fur_color = fur_color
        self._has_fur = has_fur

    @property
    def fur_color(self):
        return self._fur_color

    @property
    def has_fur(self):
        return self._has_fur

    def give_birth(self):
        return f"{self.name} is giving birth to live young."

    def make_sound(self):
        # To jest metoda abstrakcyjna w Animal, więc musimy ją tu 
        # zaimplementować lub zostawić dla konkretnych gatunków (np. Lwa)
        return "Generic mammal sound"