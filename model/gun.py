from time import time

from attrs import define, field

import model.protocols as proto
from mathematics.vector import Vector2


@define
class Gun(proto.Gun):
    _shooter: proto.RigidBody = field()
    _bullets: proto.Bullets = field()
    _cooldown: float = field()

    _last_shot_time = field(init=False, factory=time)

    def try_shoot(self, direction: Vector2) -> bool:
        assert abs(direction.length - 1) < 0.001

        if self._last_shot_time + self._cooldown > time():
            return False

        self._bullets.spawn(self._shooter.position, direction)
        self._last_shot_time = time()
        return True
