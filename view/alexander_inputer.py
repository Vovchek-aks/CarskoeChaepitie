from attrs import frozen
import arcade as arc

from view.window import Window
from model.protocols import AlexanderInputer

_JUMP = arc.key.SPACE
_LEFT = arc.key.A
_RIGHT = arc.key.D


@frozen
class AlexanderInputer(AlexanderInputer):
    _window: Window

    @property
    def _keys(self) -> set[int]:
        return self._window.pressed_keys

    def get_horizontal_direction(self) -> float:
        is_left_pressed = _LEFT in self._keys
        is_right_pressed = _RIGHT in self._keys

        horizontal = is_right_pressed - is_left_pressed

        if horizontal:
            horizontal /= abs(horizontal)

        return horizontal

    def is_jump_requested(self) -> bool:
        return _JUMP in self._keys
