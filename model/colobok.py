from attrs import define

import model.protocols as proto
from model.gun import Gun
from model.rigidbody import RigidBody
from mathematics.vector import Vector2

SPEED = 300


@define
class Colobok(proto.Colobok):
    @classmethod
    def make(cls, bullets: proto.Bullets, *, position: Vector2, speed: float, shooting_cooldown: float) -> "Colobok":
        body = RigidBody(position, speed)
        return cls(body, Gun(body, bullets, shooting_cooldown))

    _rigid_body: RigidBody
    _gun: Gun

    @property
    def rigid_body(self) -> RigidBody:
        return self._rigid_body

    @property
    def gun(self) -> Gun:
        return self._gun

    def update(self, dt: float) -> None:
        self._rigid_body.update(dt)
