from attrs import frozen, field

from mathematics.vector import Vector2Int
from observer import Event, OnEventSubscriber
import model.protocols as proto


@frozen
class CellOpener:
    _board: proto.Board

    _cell_was_opened: Event[proto.Cell, None] = field(init=False, factory=Event)
    _mine_had_exploded: Event[proto.Cell, None] = field(init=False, factory=Event)

    @property
    def cell_was_opened(self) -> OnEventSubscriber[proto.Cell, None]:
        return self._cell_was_opened.subscriber

    @property
    def mine_had_exploded(self) -> OnEventSubscriber[proto.Cell, None]:
        return self._mine_had_exploded.subscriber

    def try_open_at(self, coord: Vector2Int) -> bool:
        if coord not in self._board:
            return False

        cell = self._board.at(coord)
        if cell.is_opened:
            return False

        if cell.is_mine:
            self._mine_had_exploded.invoke(cell)
            return True

        cell.open()
        self._cell_was_opened.invoke(cell)
        return True
