from attrs import define, field

import model.protocols as proto


@define(hash=True)
class Cell(proto.Cell):
    _state: proto.CellState = field(hash=False)
    _id: int = field(init=False, hash=True)

    def __attrs_post_init__(self) -> None:
        self._id = id(self)

    @property
    def state(self) -> proto.CellState:
        return self._state

    @property
    def is_mine(self) -> bool:
        return self._state == proto.CellState.mine

    @property
    def is_closed(self) -> bool:
        return self._state == proto.CellState.closed

    @property
    def is_opened(self) -> bool:
        return self._state == proto.CellState.opened

    def open(self) -> None:
        assert self.is_closed

        self._state = proto.CellState.opened

