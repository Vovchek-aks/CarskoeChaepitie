from attrs import define, field

import model.protocols as proto
from mathematics.kinematics import get_initial_jump_speed_for


@define
class AlexanderMover:
    @classmethod
    def make(cls,
             movement_speed: float,
             jump_height: float,
             gravity: float,
             inputer: proto.AlexanderInputer,
             rigid_body: proto.AlexanderBody) -> "AlexanderMover":
        jump_initial_speed = get_initial_jump_speed_for(jump_height, gravity)
        return cls(movement_speed, jump_initial_speed, inputer, rigid_body)

    _movement_speed: float
    _jump_initial_speed: float
    _inputer: proto.AlexanderInputer
    _rigid_body: proto.AlexanderBody

    _is_grounded: bool = field(init=False, default=False)

    def update(self) -> None:
        velocity = self._rigid_body.velocity

        direction = self._inputer.get_horizontal_direction()
        if direction or self._is_grounded:
            velocity = velocity.with_x(direction * self._movement_speed)

        if self._inputer.is_jump_requested() and self._is_grounded:
            velocity = velocity.with_y(self._jump_initial_speed)

        self._rigid_body.set_velocity(velocity)

        self._is_grounded = False

    def on_had_collided_with_platform(self, platform: proto.PlatformBody) -> None:
        self._rigid_body.set_velocity(self._rigid_body.velocity.with_y(0))

        top = platform.position.y + platform.collider.shape.y
        position = self._rigid_body.position
        climb_smoothness = .85
        self._rigid_body.move_to(position.with_y(position.y * climb_smoothness +
                                                 top * (1 - climb_smoothness)))

        self._is_grounded = True
