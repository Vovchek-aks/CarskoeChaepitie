from typing import Iterator, Callable

from attrs import frozen, field

import model.protocols as proto
from observer import OnEventSubscriber, Event


@frozen
class CollisionChecker(...):
    _collider: proto.RigidBody
    _targets: Callable[[], Iterator[proto.RigidBody]]

    _had_collided: Event[proto.RigidBody, None] = field(factory=Event)

    @property
    def had_collided(self) -> OnEventSubscriber[proto.RigidBody, None]:
        ...

    def update(self, dt: float) -> None:
        for target in self._targets():
            if ...:
                self._had_collided.invoke(target)
