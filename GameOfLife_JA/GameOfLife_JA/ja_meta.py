
from typing import Callable, TypeVar

T = TypeVar("T")

def ja_attach_to(cls):
    """Decorator that dynamically attaches the function as a method to *cls*."""
    def decorator(func: Callable) -> Callable:
        setattr(cls, func.__name__, func)
        return func
    return decorator
