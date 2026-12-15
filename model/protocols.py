from abc import ABC, ABCMeta, abstractmethod
from typing import Iterator
from enum import Enum, auto

from mathematics.vector import Vector2, Vector2Int
from observer import OnEventSubscriber


class CellState(Enum):
    closed = auto()
    opened = auto()
    mine = auto()


class Cell(ABC):
    @property
    @abstractmethod
    def state(self) -> CellState:
        ...

    @property
    @abstractmethod
    def is_mine(self) -> bool:
        ...

    @property
    @abstractmethod
    def is_closed(self) -> bool:
        ...

    @property
    @abstractmethod
    def is_opened(self) -> bool:
        ...

    @abstractmethod
    def open(self) -> None:
        ...


class Board(ABC):
    @property
    @abstractmethod
    def shape(self) -> Vector2Int:
        ...

    @abstractmethod
    def at(self, coord: Vector2Int) -> Cell:
        ...

    @abstractmethod
    def coord_of(self, cell: Cell) -> Vector2Int:
        ...

    @abstractmethod
    def neighbors_of(self, cell: Cell, *, include_cell: bool = False) -> list[Cell]:
        ...

    @abstractmethod
    def __contains__(self, coord: Vector2Int) -> bool:
        ...

    @abstractmethod
    def __iter__(self) -> Iterator[Vector2Int]:
        ...
