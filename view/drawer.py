import arcade as arc
from attrs import frozen

from mathematics.vector import Vector2Int
from model.protocols import Colobok, Bullets, Bullet
from view.color import Color

BACKGROUND = Color(133, 206, 209)

COLOBOK_COLOR = Color(247, 222, 58)
COLOBOK_RADIUS = 20

BULLET_COLOR = Color(15, 15, 15)
BULLET_RADIUS = 5

@frozen
class Drawer:
    _screen_shape: Vector2Int

    def draw(self, colobok: Colobok, bullets: Bullets) -> None:
        self._draw_background()
        self._draw_colobok(colobok)

        for bullet in bullets:
            self._draw_bullet(bullet)

    def _draw_colobok(self, colobok: Colobok) -> None:
        arc.draw_circle_filled(*colobok.rigid_body.position.tuple, COLOBOK_RADIUS, COLOBOK_COLOR)

    def _draw_bullet(self, bullet: Bullet) -> None:
        arc.draw_circle_filled(*bullet.rigid_body.position.tuple, BULLET_RADIUS, BULLET_COLOR)

    def _draw_background(self) -> None:
        rectangle = arc.rect.LBWH(0, 0, *self._screen_shape.tuple)
        arc.draw_rect_filled(rectangle, BACKGROUND)
