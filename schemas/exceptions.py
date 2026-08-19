
class UserExistsException(Exception):
    """Se lanza esta excepción cuando el usuario ingresado ya existe"""
    def __init__(self, message: str = "Uno o ambos nombres de los jugadores ya existen"):
        super().__init__(message)

class UserNotFoundException(Exception):
    """Se lanza cuando el jugador no se encontró"""
    def __init__(self, message: str = "El jugador no se encontró."):
        super().__init__(message)

class InputsEmptyException(Exception):
    """Se lanza cuando hay campos vacios"""
    def __init__(self, message: str = "El nombre de jugador no puede estar vacio."):
        super().__init__(message)

class UserNameInvalidException(Exception):
    """Se lanza cuando el usuario es inválido."""
    def __init__(self, message: str = "El nombre de jugador es inválido."):
        super().__init__(message)
