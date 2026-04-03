from .employee import Employee

class Veterinarian(Employee):
    def __init__(self, name: str, specialization: str, salary: float = 5000.0):
        super().__init__(name, salary)
        self.specialization = specialization

    def perform_duty(self):
        return f"Vet {self._name} is checking animal health."

    def treat_animal(self, animal):
        animal.health += 20  # Logika leczenia
        return f"Treated {animal.name}. New health: {animal.health}%"