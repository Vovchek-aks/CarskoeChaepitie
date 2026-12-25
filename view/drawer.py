from typing import Callable, Iterable

import arcade as arc
from attrs import define

from mathematics.vector import Vector2Int
from model.protocols import Alexander, Platform
from periphery.sprite_loaders import load_alexander
from view.color import Color
from view.sprite import Sprite

PlatformsGetter = Callable[[], Iterable[Platform]]

BACKGROUND_COLOR = Color(133, 206, 209)
PLATFORM_COLOR = Color(50, 200, 129)


@define
class Drawer:
    @classmethod
    def make(cls,
             camera: arc.Camera2D,
             screen_shape: Vector2Int,
             alexander: Alexander,
             get_platforms: PlatformsGetter) -> "Drawer":
        alexander_sprite = (load_alexander()
                            .reshape(Vector2Int.from_vector2(alexander.rigid_body.collider.shape)))
        return Drawer(screen_shape, camera, alexander_sprite, alexander, get_platforms)

    _screen_shape: Vector2Int
    _camera: arc.Camera2D
    _alexander_sprite: Sprite
    _alexander: Alexander
    _get_platforms: PlatformsGetter

    def draw(self) -> None:
        self._camera.use()

        self._draw_background()
        self._draw_alexander()

        for platform in self._get_platforms():
            self._draw_platform(platform)

    def _draw_alexander(self) -> None:
        self._alexander_sprite.blit_at(self._alexander.rigid_body.position)

    @staticmethod
    def _draw_platform(platform: Platform) -> None:
        position = platform.rigid_body.position
        shape = platform.rigid_body.collider.shape

        rectangle = arc.rect.LBWH(*position, *shape)
        arc.draw_rect_filled(rectangle, PLATFORM_COLOR)


    def _draw_background(self) -> None:
        rectangle = arc.rect.LBWH(*self._camera.bottom_left, *self._screen_shape.tuple)
        arc.draw_rect_filled(rectangle, BACKGROUND_COLOR)
