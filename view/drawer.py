from pathlib import Path

import arcade as arc
from attrs import define

from mathematics.vector import Vector2Int
from model.protocols import Colobok, Bullets, Bullet
from view.color import Color
from view.sprite import Sprite

SPRITES_FOLDER = Path("data") / "sprites"

BACKGROUND = Color(133, 206, 209)

COLOBOK_RADIUS = 20
COLOBOK_SPRITE = (Sprite.load_raw_image(SPRITES_FOLDER / "colobok.png")
                  .reshape(Vector2Int.ones() * 2 * COLOBOK_RADIUS)
                  .with_pivot_from_ratios(.5, .5))

BULLET_COLOR = Color(15, 15, 15)
BULLET_RADIUS = 5

@define
class Drawer:
    _screen_shape: Vector2Int
    _colobok: Sprite = COLOBOK_SPRITE

    def draw(self, colobok: Colobok, bullets: Bullets) -> None:
        self._draw_background()

        for bullet in bullets:
            self._draw_bullet(bullet)

        self._draw_colobok(colobok)

    def _draw_colobok(self, colobok: Colobok) -> None:
        self._colobok.blit_at(colobok.rigid_body.position)

    def _draw_bullet(self, bullet: Bullet) -> None:
        arc.draw_circle_filled(*bullet.rigid_body.position.tuple, BULLET_RADIUS, BULLET_COLOR)

    def _draw_background(self) -> None:
        rectangle = arc.rect.LBWH(0, 0, *self._screen_shape.tuple)
        arc.draw_rect_filled(rectangle, BACKGROUND)
