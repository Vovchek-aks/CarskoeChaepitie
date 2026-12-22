from typing import Iterable, Callable

from attrs import frozen, field

import model.protocols as proto
from observer import OnEventSubscriber, Event


@frozen
class CollisionChecker(proto.CollisionChecker):
    _collider: proto.RigidBody
    _get_targets: Callable[[], Iterable[proto.RigidBody]]

    _had_collided: Event[proto.RigidBody, None] = field(factory=Event)

    @property
    def had_collided(self) -> OnEventSubscriber[proto.RigidBody, None]:
        return self._had_collided.subscriber

    def check(self) -> None:
        for target in self._get_targets():
            if self._collider.is_colliding_with(target):
                self._had_collided.invoke(target)
