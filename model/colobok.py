from attrs import define

import model.protocols as proto
from mathematics.vector import Vector2


@define
class Colobok(proto.Colobok):
    _position: Vector2
    _velocity: Vector2 = Vector2.zero()
    _borders: Vector2 = Vector2(100, 1_000)

    @property
    def position(self) -> Vector2:
        return self._position

    @property
    def velocity(self) -> Vector2:
        return self._velocity

    def update(self, dt: float) -> None:
        self._position += self._velocity * dt

        if self._position.x > self._borders.r:
            self._velocity = self._velocity.with_x(-abs(self.velocity.x))

        if self._position.x < self._borders.l:
            self._velocity = self._velocity.with_x(abs(self.velocity.x))

