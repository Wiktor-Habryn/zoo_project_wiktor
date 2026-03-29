from abc import ABC, abstractmethod

class Animal(ABC):
    _next_id: int = 1 

    def __init__(self, name: str, species: str, age: int):
        self._id = Animal._next_id
        Animal._next_id += 1
        self._name = name
        self._species = species
        self.age = age
        self._health = 100

    @property
    def id(self) -> int:
        return self._id
    
    @property
    def name(self) -> str:
        return self._name
    
    @property
    def species(self) -> str:
        return self._species

    @name.setter
    def name(self, value: str):
        if not value:
            raise ValueError("Imię nie może być puste!")
        self._name = value

    @property
    def health(self) -> int:
        return self._health
    
    @health.setter
    def health(self, value: int):
        # Clamping - trzymanie wartości w przedziale 0-100
        self._health = max(0, min(100, value))
    
    @abstractmethod
    def make_sound(self) -> str:
        """Każdy konkretny gatunek musi ryczeć, trąbić itp."""
        pass

    @abstractmethod
    def diet(self) -> str:
        """Każdy konkretny gatunek musi mieć swoją dietę."""
        pass

    def feed(self) -> str:
        self.health += 10
        return f"{self.name} zjadł posiłek. Aktualne zdrowie: {self.health}%"
    
    def __str__(self) -> str:
        return f"[{self.id}] {self.name} ({self.species}), Zdrowie: {self.health}%"


class Mammal(Animal):
    def __init__(self, name: str, species: str, age: int, fur_color: str = "Brown"):
        super().__init__(name, species, age)
        self.fur_color = fur_color

    def diet(self) -> str:
        return "Karma dla ssaków"

    def give_birth(self) -> str:
        return f"{self.name} karmi młode mlekiem."


class Bird(Animal):
    def __init__(self, name, species, age, wingspan=1.0, can_fly=True):
        super().__init__(name, species, age)
        self.wingspan = wingspan
        self.can_fly = can_fly 

    def diet(self) -> str:
        return "Ziarno i owady"

    def fly(self) -> str:
        return f"{self.name} wzbija się w powietrze!" if self.can_fly else f"{self.name} nie lata."


class Reptile(Animal):
    def __init__(self, name, species, age, is_venomous=False):
        super().__init__(name, species, age)
        self.is_venomous = is_venomous

    def diet(self) -> str:
        return "Małe kręgowce lub owady"
    
    def bask(self) -> str:
        return f"{self.name} wygrzewa się na słońcu."
    

class Lion(Mammal):
    def __init__(self, name, age, mane=True):
        super().__init__(name, "Lew", age)
        self.mane = mane

    def make_sound(self) -> str:
        return "ROAR"

class Elephant(Mammal):
    def __init__(self, name, age, tusk_length=0.5):
        super().__init__(name, "Słoń", age)
        self.tusk_length = tusk_length

    def make_sound(self) -> str:
        return "TOOT" 

class Monkey(Mammal):
    def __init__(self, name, age):
        super().__init__(name, "Małpa", age)

    def make_sound(self) -> str:
        return "Uu Aa Aa"

class Eagle(Bird):
    def __init__(self, name, age):
        super().__init__(name, "Orzeł", age)

    def make_sound(self) -> str:
        return "Kee-agh"

class Penguin(Bird):
    def __init__(self, name, age):
        super().__init__(name, "Pingwin", age, can_fly=False)

    def make_sound(self) -> str:
        return "Honk Honk"

class Crocodile(Reptile):
    def __init__(self, name, age, length=3.0):
        super().__init__(name, "Krokodyl", age)
        self.length = length

    def make_sound(self) -> str:
        return "Grrr"