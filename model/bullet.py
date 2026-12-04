from attrs import define, field

import model.protocols as proto
from model.rigidbody import RigidBody
from mathematics.vector import Vector2

SPEED = 300


@define(hash=True)
class Bullet(proto.Bullet):
    @classmethod
    def make(cls, position: Vector2, speed: float) -> "Bullet":
        return cls(RigidBody(position, speed))

    _rigid_body: RigidBody = field(hash=False)

    _id: int = field(default=0, hash=True)

    def __attrs_post_init__(self) -> None:
        self._id = id(self)

    @property
    def rigid_body(self) -> RigidBody:
        return self._rigid_body

    def update(self, dt: float) -> None:
        self._rigid_body.update(dt)
