from __future__ import annotations

from typing import Generic, Iterable, Iterator, List, TypeVar

T = TypeVar("T")


class Pila(Generic[T]):
    """Pila LIFO usando list."""

    def __init__(self, items: Iterable[T] | None = None) -> None:
        self._data: List[T] = list(items) if items else []

    def push(self, item: T) -> None:
        self._data.append(item)

    def pop(self) -> T:
        if not self._data:
            raise IndexError("Pop desde pila vacía")
        return self._data.pop()

    def peek(self) -> T:
        if not self._data:
            raise IndexError("Peek desde pila vacía")
        return self._data[-1]

    def is_empty(self) -> bool:
        return not self._data

    def __len__(self) -> int:
        return len(self._data)

    def __iter__(self) -> Iterator[T]:
        # Iteración desde el tope hacia la base
        return reversed(self._data)
