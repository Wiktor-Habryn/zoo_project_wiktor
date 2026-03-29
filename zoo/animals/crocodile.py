from .reptile import Reptile

class Crocodile(Reptile):
    def __init__(self, name: str, age: int):
        # Krokodyle zazwyczaj nie są jadowite w sensie toksyn, więc False
        super().__init__(name, age, is_venomous=False)

    def make_sound(self):
        return "Snaps jaws! 🐊"