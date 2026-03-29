from .employee import Employee

class Guide(Employee):
    def __init__(self, name: str, languages: list):
        super().__init__(name)
        self.languages = languages

    def perform_duty(self):
        langs = ", ".join(self.languages)
        return f"{self.name} is leading a tour in: {langs}."