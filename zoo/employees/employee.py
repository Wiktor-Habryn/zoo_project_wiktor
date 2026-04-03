from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, name: str, salary: float = 3000.0):
        self._name = name
        self._salary = salary
        self._assigned_enclosures = []

    def add_enclosure(self, enclosure):
        if enclosure not in self._assigned_enclosures:
            self._assigned_enclosures.append(enclosure)

    @abstractmethod
    def perform_duty(self):
        pass