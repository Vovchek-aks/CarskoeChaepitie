from pathlib import Path

import arcade as arc
from attrs import define

from mathematics.vector import Vector2Int
from model.protocols import Colobok, Bullets
from view.bullets_drawer import BulletsDrawer
from view.color import Color
from view.sprite import Sprite
from view.sprites_pool import SpritesPool

SPRITES_FOLDER = Path("data") / "sprites"

BACKGROUND = Color(133, 206, 209)

COLOBOK_RADIUS = 20
COLOBOK_SPRITE = (Sprite.load_raw_image(SPRITES_FOLDER / "colobok.png")
                  .reshape(Vector2Int.ones() * 2 * COLOBOK_RADIUS)
                  .with_pivot_from_ratios(.5, .5))

@define
class Drawer:
    @classmethod
    def make(cls, screen_shape: Vector2Int, bullets: Bullets) -> "Drawer":
        pool = SpritesPool()
        return Drawer(screen_shape, pool, BulletsDrawer.make(bullets, pool))

    _screen_shape: Vector2Int
    _pool: SpritesPool
    _bullets: BulletsDrawer
    _colobok: Sprite = COLOBOK_SPRITE

    def draw(self, colobok: Colobok) -> None:
        self._draw_background()

        self._bullets.update_sprites()
        self._pool.sprite_list.draw()

        self._draw_colobok(colobok)

    def _draw_colobok(self, colobok: Colobok) -> None:
        self._colobok.blit_at(colobok.rigid_body.position)

    def _draw_background(self) -> None:
        rectangle = arc.rect.LBWH(0, 0, *self._screen_shape.tuple)
        arc.draw_rect_filled(rectangle, BACKGROUND)
