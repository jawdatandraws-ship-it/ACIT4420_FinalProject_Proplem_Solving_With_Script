
class JAGridDimensionError(ValueError):
    """Raised when grid dimensions are invalid (<= 0)."""
    pass

class JAPatternParseError(ValueError):
    """Raised when a pattern file cannot be parsed."""
    pass

class JARuleNotFoundError(KeyError):
    """Raised when a requested rule is not registered."""
    pass
