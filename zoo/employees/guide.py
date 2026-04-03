from .employee import Employee

class Guide(Employee):
    def __init__(self, name: str, languages: list, salary: float = 3500.0):
        super().__init__(name, salary)
        self._languages = languages

    def perform_duty(self):
        langs = ", ".join(self._languages)
        return f"Guide {self._name} is leading a tour in: {langs}."