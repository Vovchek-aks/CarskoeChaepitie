from attrs import frozen
import arcade as arc

from mathematics.vector import Vector2
from model.protocols import Colobok
from view.window import Window


@frozen
class ColobokDirectionInputer:
    @classmethod
    def make(cls, window: Window, colobok: Colobok) -> "ColobokDirectionInputer":
        self = cls(window, colobok)
        window.update_started.subscribe(self._update)
        return self

    _window: Window
    _colobok: Colobok

    def _update(self, _: float) -> None:
        keys = self._window.pressed_keys
        is_w_pressed = arc.key.W in keys
        is_a_pressed = arc.key.A in keys
        is_s_pressed = arc.key.S in keys
        is_d_pressed = arc.key.D in keys

        x = is_d_pressed - is_a_pressed
        y = is_w_pressed - is_s_pressed

        direction = Vector2(x, y)
        if direction:
            direction = direction.normalized

        self._colobok.set_movement_direction(direction)
