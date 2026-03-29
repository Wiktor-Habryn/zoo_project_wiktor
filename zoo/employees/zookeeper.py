from .employee import Employee

class Zookeeper(Employee):
    def __init__(self, name: str, assigned_enclosure: str):
        super().__init__(name)
        self.assigned_enclosure = assigned_enclosure

    def perform_duty(self):
        return f"{self.name} is cleaning and feeding animals in {self.assigned_enclosure}."