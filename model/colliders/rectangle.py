from attrs import frozen

import model.protocols as proto
from mathematics.vector import Vector2


@frozen
class ColliderRectangle(proto.ColliderRectangle):
    _shape: Vector2

    @property
    def shape(self) -> Vector2:
        return self._shape

    def is_colliding_with(self, other: proto.Collider, self_position: Vector2, other_position: Vector2) -> bool:
        if not isinstance(other, ColliderRectangle):
            # return other.is_colliding_with(self, self_position, other_position)
            return False

        for corner in self.get_corners(self_position):
            if other.is_containing_point(corner, other_position):
                return True

        for corner in other.get_corners(other_position):
            if self.is_containing_point(corner, self_position):
                return True

        return False

    def is_containing_point(self, point: Vector2, position: Vector2) -> bool:
        return (position.x < point.x < position.x + self._shape.x and
                position.y < point.y < position.y + self._shape.y)

    def get_corners(self, position: Vector2) -> tuple[Vector2, Vector2, Vector2, Vector2]:
        return (
            position,
            position + Vector2.right() * self._shape.x,
            position + Vector2.up() * self._shape.y,
            position + self._shape
        )
