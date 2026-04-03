from .animal import Animal

class Mammal(Animal):
    def __init__(self, animal_id: int, name: str, age: int, health: int = 100, fur_color: str = "Gray"):
        super().__init__(animal_id, name, age, health)
        self._fur_color = fur_color

    @property
    def fur_color(self):
        return self._fur_color

    def give_birth(self):
        # Używamy self.name, bo pobieramy je z klasy Animal
        return f"{self.name} is giving birth to live young."

    def make_sound(self):
        return "Generic mammal sound"