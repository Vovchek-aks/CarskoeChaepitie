from attrs import define

import model.protocols as proto
from mathematics.vector import Vector2


@define
class RigidBody[T: proto.Collider](proto.RigidBody):
    _position: Vector2
    _collider: T
    _velocity: Vector2 = Vector2.zero()

    @property
    def position(self) -> Vector2:
        return self._position

    @property
    def velocity(self) -> Vector2:
        return self._velocity

    @property
    def collider(self) -> T:
        return self._collider

    def move_to(self, position: Vector2) -> None:
        self._position = position

    def is_colliding_with(self, other: "RigidBody") -> bool:
        return self.collider.is_colliding_with(other.collider, self.position, other.position)

    def add_velocity(self, additional_velocity: Vector2) -> None:
        self._velocity += additional_velocity

    def stop(self) -> None:
        self._velocity = Vector2.zero()

    def update(self, dt: float) -> None:
        self._position += self._velocity * dt