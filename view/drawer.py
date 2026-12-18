import arcade as arc
from attrs import define

from mathematics.vector import Vector2Int
from model.cell_opener import CellOpener
from model.protocols import Board
from view.bord_drawer import BoardDrawer
from view.color import Color

BACKGROUND = Color(133, 206, 209)

@define
class Drawer:
    @classmethod
    def make(cls, screen_shape: Vector2Int, board: Board, opener: CellOpener) -> "Drawer":
        return Drawer(screen_shape, BoardDrawer.make(board, screen_shape, opener))

    _screen_shape: Vector2Int
    _bord_drawer: BoardDrawer

    def draw(self) -> None:
        self._draw_background()

        self._bord_drawer.draw()

    def _draw_background(self) -> None:
        rectangle = arc.rect.LBWH(0, 0, *self._screen_shape.tuple)
        arc.draw_rect_filled(rectangle, BACKGROUND)
