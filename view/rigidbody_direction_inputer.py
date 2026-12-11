from attrs import frozen
import arcade as arc

from mathematics.vector import Vector2
from model.protocols import RigidBody
from view.window import Window


@frozen
class RigidBodyDirectionInputer:
    @classmethod
    def make(cls, window: Window, body: RigidBody) -> "RigidBodyDirectionInputer":
        self = cls(window, body)
        window.update_started.subscribe(self._update)
        return self

    _window: Window
    _body: RigidBody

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

        self._body.set_movement_direction(direction)
