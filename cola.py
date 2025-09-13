from __future__ import annotations
from collections import deque
from typing import Deque, Generic, Iterable, Iterator, TypeVar

T = TypeVar("T")


class Cola(Generic[T]):
    """Cola FIFO usando deque."""

    def __init__(self, items: Iterable[T] | None = None) -> None:
        self._dq: Deque[T] = deque(items or [])

    def enqueue(self, item: T) -> None:
        self._dq.append(item)

    def dequeue(self) -> T:
        if not self._dq:
            raise IndexError("Dequeue desde cola vacía")
        return self._dq.popleft()

    def peek(self) -> T:
        if not self._dq:
            raise IndexError("Peek desde cola vacía")
        return self._dq[0]

    def __len__(self) -> int:
        return len(self._dq)

    def __iter__(self) -> Iterator[T]:
        return iter(self._dq)

    def is_empty(self) -> bool:
        return not self._dq
