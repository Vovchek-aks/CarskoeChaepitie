from typing import Callable, Iterable

from attrs import define

import model.protocols as proto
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
             get_platforms: Callable[[], Iterable[proto.Platform]]) -> "Alexander":
        body = RigidBody(position, ColliderRectangle(shape))
        collision_checker = CollisionChecker(body, lambda: (platform.rigid_body for platform in get_platforms()))
        self = cls(body, collision_checker)
        collision_checker.had_collided.subscribe(self._on_had_collided_with_platform)
        return self

    _rigid_body: RigidBody[ColliderRectangle]
    _collision_checker: CollisionChecker

    @property
    def rigid_body(self) -> RigidBody[ColliderRectangle]:
        return self._rigid_body

    def update(self, dt: float) -> None:
        self._rigid_body.update(dt)
        self._collision_checker.check()

    def _on_had_collided_with_platform(self, platform: RigidBody[ColliderRectangle]) -> None:
        self._rigid_body.stop()

        top = platform.position.y + platform.collider.shape.y
        self.rigid_body.move_to(self._rigid_body.position.with_y(top))
