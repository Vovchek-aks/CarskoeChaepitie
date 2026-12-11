from attrs import define, field

from model.rigidbody import RigidBody
from mathematics.vector import Vector2


@define(hash=True)
class Coin:
    @classmethod
    def make(cls, position: Vector2, worth: int = 1) -> "Coin":
        return cls(RigidBody(position, 0), worth)

    _rigid_body: RigidBody = field(hash=False)
    _worth: int = field(hash=False, default=1)

    _id: int = field(default=0, hash=True)

    def __attrs_post_init__(self) -> None:
        self._id = id(self)

    @property
    def rigid_body(self) -> RigidBody:
        return self._rigid_body

    def update(self, dt: float) -> None:
        self._rigid_body.update(dt)
