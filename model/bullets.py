from typing import Iterator

from attrs import frozen, field

import model.protocols as proto
from model.bullet import Bullet
from mathematics.vector import Vector2
from observer import Event, OnEventSubscriber

BULLET_SPEED = 500


@frozen
class Bullets(proto.Bullets):
    _max_bullet_fly_distance: float = 1_500
    _spawn_position_of: dict[Bullet, Vector2] = field(factory=dict)

    _bullet_was_spawned: Event[Bullet, None] = field(factory=Event)
    _bullet_was_deleted: Event[Bullet, None] = field(factory=Event)

    @property
    def bullet_was_spawned(self) -> OnEventSubscriber[Bullet, None]:
        return self._bullet_was_spawned.subscriber

    @property
    def bullet_was_deleted(self) -> OnEventSubscriber[Bullet, None]:
        return self._bullet_was_deleted.subscriber

    def spawn(self, position: Vector2, direction: Vector2) -> Bullet:
        bullet = Bullet.make(position, BULLET_SPEED)
        bullet.rigid_body.set_movement_direction(direction)
        self._spawn_position_of[bullet] = position

        self._bullet_was_spawned.invoke(bullet)
        return bullet

    def delete(self, bullet: Bullet) -> None:
        assert bullet in self._spawn_position_of
        self._spawn_position_of.pop(bullet)

        self._bullet_was_deleted.invoke(bullet)

    def update(self, dt: float) -> None:
        to_delete = list[Bullet]()
        for bullet, spawn_position in self._spawn_position_of.items():
            bullet.update(dt)

            if (bullet.rigid_body.position - spawn_position).length > self._max_bullet_fly_distance:
                to_delete.append(bullet)

        for bullet in to_delete:
            self.delete(bullet)

    def __iter__(self) -> Iterator[Bullet]:
        return iter(self._spawn_position_of.keys())

