from .employee import Employee

class Veterinarian(Employee):
    def __init__(self, name: str, specialization: str):
        super().__init__(name)
        self.specialization = specialization

    def perform_duty(self):
        return f"{self.name} is checking animal health (Specialization: {self.specialization})."