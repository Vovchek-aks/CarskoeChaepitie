from attrs import frozen

from mathematics.vector import Vector2Int, Vector2


@frozen
class UnderCursorCoordGetter:
    _screen_shape: Vector2Int
    _board_shape: Vector2Int

    def get(self, mouse_position: Vector2) -> Vector2Int:
        normalized_position = mouse_position / self._screen_shape.x
        return Vector2Int(int(normalized_position.x * self._board_shape.x),
                          int(normalized_position.y * self._board_shape.y))
