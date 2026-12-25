from attrs import frozen, field

from mathematics.vector import Vector2
import model.protocols as proto


@frozen
class Gravity(proto.Gravity):
    _fallings: list[proto.RigidBody]
    _gravity: Vector2 = -100 * Vector2.up()

    def update(self, dt: float) -> None:
        for falling in self._fallings:
            falling.set_velocity(falling.velocity + self._gravity * dt)
