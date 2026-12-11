from attrs import define

import model.protocols as proto
from mathematics.vector import Vector2


@define
class RigidBody(proto.RigidBody):
    _position: Vector2
    _collider: proto.Collider
    _speed: float
    _velocity: Vector2 = Vector2.zero()

    @property
    def position(self) -> Vector2:
        return self._position

    @property
    def velocity(self) -> Vector2:
        return self._velocity

    def set_movement_direction(self, direction: Vector2) -> None:
        assert abs(direction.length - 1) < 0.001 or not direction

        self._velocity = direction * self._speed

    def update(self, dt: float) -> None:
        self._position += self._velocity * dt