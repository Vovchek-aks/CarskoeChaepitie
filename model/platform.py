from attrs import define

import model.protocols as proto
from model.colliders import ColliderRectangle
from model.rigidbody import RigidBody
from mathematics.vector import Vector2


@define
class Platform(proto.Platform):
    @classmethod
    def make(cls, *, position: Vector2, shape: Vector2) -> "Platform":
        body = RigidBody(position, ColliderRectangle(shape))
        return cls(body)

    _rigid_body: RigidBody[ColliderRectangle]

    @property
    def rigid_body(self) -> RigidBody[ColliderRectangle]:
        return self._rigid_body

    def update(self, dt: float) -> None:
        self._rigid_body.update(dt)
