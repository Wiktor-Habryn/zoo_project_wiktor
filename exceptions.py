class ZooError(Exception):
    """Bazowy wyjątek dla wszystkich błędów w zoo."""
    pass

class EnclosureFullError(ZooError):
    """Rzucamy gdy wybieg jest pełny"""
    pass

class AnimalNotFoundError(ZooError):
    """Rzucamy gdy nie znaleziono danego zwierzęcia."""
    pass

class InvalidAnimalDataError(ZooError):
    """Rzucamy gdy dane zwierzęcia są nieprawidłowe."""
    pass