from typing import Callable, Iterable

from attrs import define

import model.protocols as proto
from model.alexander_mover import AlexanderMover
from model.colliders import ColliderRectangle
from model.collision_checker import CollisionChecker
from model.rigidbody import RigidBody
from mathematics.vector import Vector2


@define
class Alexander(proto.Alexander):
    @classmethod
    def make(cls,
             *,
             position: Vector2,
             shape: Vector2,
             movement_speed: float,
             jump_height: float,
             gravity: float,
             inputer: proto.AlexanderInputer,
             get_platforms: Callable[[], Iterable[proto.Platform]]) -> "Alexander":
        body = RigidBody(position, ColliderRectangle(shape))
        mover = AlexanderMover.make(movement_speed, jump_height, gravity, inputer, body)
        collision_checker = CollisionChecker(body, lambda: (platform.rigid_body for platform in get_platforms()))
        collision_checker.had_collided.subscribe(mover.on_had_collided_with_platform)
        return cls(body, mover, collision_checker)

    _rigid_body: proto.AlexanderBody
    _mover: proto.AlexanderMover
    _collision_checker: CollisionChecker

    @property
    def rigid_body(self) -> proto.AlexanderBody:
        return self._rigid_body

    def update(self, dt: float) -> None:
        self._mover.update()
        self._rigid_body.update(dt)
        self._collision_checker.check()
