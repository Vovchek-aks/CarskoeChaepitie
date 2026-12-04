from attrs import define

import model.protocols as proto
from mathematics.vector import Vector2

SPEED = 300


@define
class Colobok(proto.Colobok):
    _position: Vector2
    _velocity: Vector2 = Vector2.zero()

    @property
    def position(self) -> Vector2:
        return self._position

    @property
    def velocity(self) -> Vector2:
        return self._velocity

    def set_movement_direction(self, direction: Vector2) -> None:
        assert abs(direction.length - 1) < 0.001 or not direction

        self._velocity = direction * SPEED

    def update(self, dt: float) -> None:
        self._position += self._velocity * dt

