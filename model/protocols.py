from abc import ABC, ABCMeta, abstractmethod
from typing import Iterator

from mathematics.vector import Vector2
from observer import OnEventSubscriber


class Collider(ABC):
    @abstractmethod
    def is_colliding_with(self, other: "Collider", self_position: Vector2, other_position: Vector2) -> bool:
        ...


class ColliderRectangle(Collider, metaclass=ABCMeta):
    @property
    @abstractmethod
    def shape(self) -> Vector2:
        ...

    @abstractmethod
    def is_containing_point(self, point: Vector2, position: Vector2) -> bool:
        ...

    @abstractmethod
    def get_corners(self, position: Vector2) -> tuple[Vector2, Vector2, Vector2, Vector2]:
        ...


class ColliderCircle(Collider, metaclass=ABCMeta):
    @property
    @abstractmethod
    def radius(self) -> float:
        ...


class RigidBody[T: Collider](ABC):
    @property
    @abstractmethod
    def position(self) -> Vector2:
        ...

    @property
    @abstractmethod
    def velocity(self) -> Vector2:
        ...

    @property
    @abstractmethod
    def collider(self) -> T:
        ...

    @abstractmethod
    def move_to(self, position: Vector2) -> None:
        ...

    @abstractmethod
    def is_colliding_with(self, other: "RigidBody") -> bool:
        ...

    @abstractmethod
    def set_velocity(self, velocity: Vector2) -> None:
        ...

    @abstractmethod
    def update(self, dt: float) -> None:
        ...


AlexanderBody = RigidBody[ColliderRectangle]
PlatformBody = RigidBody[ColliderRectangle]


class CollisionChecker(ABC):
    @property
    @abstractmethod
    def had_collided(self) -> OnEventSubscriber[RigidBody, None]:
        ...

    @abstractmethod
    def check(self) -> None:
        ...


class Gravity(ABC):
    @abstractmethod
    def update(self, dt: float) -> None:
        ...


class Alexander(ABC):
    @property
    @abstractmethod
    def rigid_body(self) -> AlexanderBody:
        ...

    @abstractmethod
    def update(self, dt: float) -> None:
        ...


class AlexanderInputer(ABC):
    @abstractmethod
    def get_horizontal_direction(self) -> float:
        ...

    @abstractmethod
    def is_jump_requested(self) -> bool:
        ...


class AlexanderMover(ABC):
    @abstractmethod
    def update(self) -> None:
        ...

    @abstractmethod
    def on_had_collided_with_platform(self, platform: PlatformBody) -> None:
        ...


class Platform(ABC):
    @property
    @abstractmethod
    def rigid_body(self) -> PlatformBody:
        ...

    @abstractmethod
    def update(self, dt: float) -> None:
        ...
