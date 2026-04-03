from .employee import Employee

class Zookeeper(Employee):
    def perform_duty(self):
        return f"Zookeeper {self._name} is cleaning enclosures and feeding animals."