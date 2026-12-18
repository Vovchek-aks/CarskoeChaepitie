import random
from itertools import product
from typing import Iterator

from attrs import frozen

import model.protocols as proto
from mathematics.vector import Vector2Int
from model.cell import Cell


@frozen
class Board(proto.Board):
    @classmethod
    def make(cls, shape: Vector2Int, *, mines_ratio: float) -> "Board":
        assert 0 <= mines_ratio <= 1

        cells_count = shape.x * shape.y
        mines_count = round(cells_count * mines_ratio)
        mines = random.sample(range(cells_count), mines_count)
        cells = tuple(Cell(proto.CellState.mine
                           if index in mines else
                           proto.CellState.closed)
                      for index in range(cells_count))

        return cls(shape, cells,
                   {cell: index for index, cell in enumerate(cells)})

    _shape: Vector2Int
    _cells: tuple[Cell, ...]
    _index_of: dict[Cell, int]

    def __attrs_post_init__(self) -> None:
        assert self._shape.x > 0
        assert self._shape.y > 0
        assert (self._shape.x * self._shape.y
                == len(self._cells))

    @property
    def shape(self) -> Vector2Int:
        return self._shape

    def at(self, coord: Vector2Int) -> Cell:
        assert coord in self

        return self._cells[coord.x + coord.y * self._shape.x]

    def coord_of(self, cell: Cell) -> Vector2Int:
        index = self._index_of[cell]
        y, x = divmod(index, self._shape.x)
        return Vector2Int(x, y)

    def neighbors_of(self, cell: Cell, *, include_cell: bool = False) -> set[Cell]:
        coord = self.coord_of(cell)
        neighbors = set[Cell]()
        for delta in map(Vector2Int.from_tuple, product(range(-1, 2), range(-1, 2))):
            if delta == Vector2Int.zero() and not include_cell:
                continue

            if coord + delta in self:
                neighbors.add(self.at(coord + delta))

        return neighbors

    def __contains__(self, coord: Vector2Int) -> bool:
        return (0 <= coord.x < self._shape.x and
                0 <= coord.y < self._shape.y)

    def __iter__(self) -> Iterator[Vector2Int]:
        return map(Vector2Int.from_tuple, product(range(self._shape.x),
                                                  range(self._shape.y)))
