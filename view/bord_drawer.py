from attrs import frozen, field
import arcade as arc

from mathematics.vector import Vector2Int, Vector2
from model.cell_opener import CellOpener
from model.protocols import Board, Cell
from view.color import Color
from view.sprite import Sprite
from view.sprites_pool import SpritesPool
import periphery.sprite_loaders as sprite_loaders

MARGIN_RATIO = .2

LINE_COLOR = Color(0, 0, 0)


ShapeList = arc.shape_list.ShapeElementList


@frozen
class BoardDrawer:
    @classmethod
    def make(cls, board: Board, screen_shape: Vector2Int, opener: CellOpener) -> "BoardDrawer":
        assert board.shape.x / board.shape.y >= screen_shape.x / screen_shape.y

        closed_sprite = sprite_loaders.get_closed()
        mine_sprite = sprite_loaders.get_mine()

        pool = SpritesPool()
        self = cls(board, screen_shape, pool, closed_sprite, mine_sprite)
        opener.cell_was_opened.subscribe(self._on_cell_was_opened)
        opener.mine_had_exploded.subscribe(self._on_mine_had_exploded)

        for coord in board:
            sprite = cls._add_sprite_at(coord, closed_sprite, pool, self._cell_side)
            sprite.visible = True
            self._closed_sprite_at[coord] = sprite

            if not board.at(coord).is_mine:
                continue

            sprite = cls._add_sprite_at(coord, mine_sprite, pool, self._cell_side)
            sprite.visible = False
            self._mine_sprite_at[coord] = sprite

        for x in range(1, board.shape.x):
            x *= self._cell_side
            self._shape_list.append(arc.shape_list.create_line(x, 0, x, board.shape.y * self._cell_side,
                                                               LINE_COLOR.tuple4))

        for y in range(1, board.shape.y + 1):
            y *= self._cell_side
            self._shape_list.append(arc.shape_list.create_line(0, y, board.shape.x * self._cell_side, y,
                                                               LINE_COLOR.tuple4))

        return self

    @classmethod
    def _add_sprite_at(cls, coord: Vector2Int, sprite: Sprite, pool: SpritesPool, side: float) -> arc.Sprite:
        sprite = pool.get(sprite)
        sprite.position = (coord.as_vector2 + .5) * side
        sprite.size = Vector2.ones() * side * (1 - MARGIN_RATIO)
        return sprite

    _board: Board
    _screen_shape: Vector2Int
    _pool: SpritesPool
    _closed_sprite: Sprite
    _mine_sprite: Sprite
    _closed_sprite_at: dict[Vector2Int, arc.Sprite] = field(factory=dict)
    _mine_sprite_at: dict[Vector2Int, arc.Sprite] = field(factory=dict)
    _shape_list: ShapeList = field(factory=ShapeList)

    @property
    def _cell_side(self) -> float:
        return self._screen_shape.x / self._board.shape.x

    def draw(self) -> None:
        self._pool.sprite_list.draw()
        self._shape_list.draw()

    def _on_cell_was_opened(self, cell: Cell) -> None:
        self._closed_sprite_at[self._board.coord_of(cell)].visible = False

    def _on_mine_had_exploded(self, _: Cell) -> None:
        for coord, sprite in self._closed_sprite_at.items():
            cell = self._board.at(coord)
            if not cell.is_mine:
                continue

            self._closed_sprite_at[coord].visible = False
            self._mine_sprite_at[coord].visible = True

