from typing import Callable

from attrs import frozen
import arcade as arc

from mathematics.vector import Vector2


@frozen
class CameraMover:
    _camera: arc.Camera2D
    _get_target_position: Callable[[], Vector2]
    _target_max_speed: float
    _max_distance_to_target: float

    def update(self, dt: float) -> None:
        position = Vector2(*self._camera.position)

        target_position = self._get_target_position()
        delta = target_position - position

        if not delta:
            return

        speed = self._target_max_speed * (delta.length / self._max_distance_to_target) ** 2

        position += speed * delta.normalized * dt
        self._camera.position = position.tuple
