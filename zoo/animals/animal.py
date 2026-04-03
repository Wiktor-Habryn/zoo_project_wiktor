from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, animal_id: int, name: str, age: int, health: int = 100):
        self._id = animal_id
        self._name = name
        self._age = age
        self.health = health  # Wywołuje setter z walidacją

    @property
    def id(self): return self._id

    @property
    def name(self): return self._name

    @property
    def health(self): return self._health

    @health.setter
    def health(self, value):
        # Mechanizm clamping 0-100 (Logika biznesowa)
        self._health = max(0, min(100, value))

    @abstractmethod
    def make_sound(self):
        pass

    def __str__(self):
        return f"[{self._id}] {self._name} ({self.__class__.__name__}) - Health: {self._health}%"

    def __eq__(self, other):
        return isinstance(other, Animal) and self._id == other._id