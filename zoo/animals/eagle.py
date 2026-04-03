from .bird import Bird

class Eagle(Bird):
    def __init__(self, animal_id: int, name: str, age: int, health: int = 100, wingspan: float = 2.1):
        # Bird też musi mieć w __init__ animal_id (pamiętaj o tym!)
        super().__init__(animal_id, name, age, wingspan, health)

    def make_sound(self):
        return "Screech"