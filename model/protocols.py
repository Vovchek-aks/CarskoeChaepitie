from abc import ABC, ABCMeta, abstractmethod
from typing import Iterator

from mathematics.vector import Vector2
from observer import OnEventSubscriber


class RigidBody(ABC):
    @property
    @abstractmethod
    def position(self) -> Vector2:
        ...

    @property
    @abstractmethod
    def velocity(self) -> Vector2:
        ...

    @abstractmethod
    def set_movement_direction(self, direction: Vector2) -> None:
        ...

    @abstractmethod
    def update(self, dt: float) -> None:
        ...


class Colobok(ABC):
    @property
    @abstractmethod
    def rigid_body(self) -> RigidBody:
        ...

    @property
    @abstractmethod
    def gun(self) -> "Gun":
        ...

    @abstractmethod
    def update(self, dt: float) -> None:
        ...


class Bullet(ABC):
    @property
    @abstractmethod
    def rigid_body(self) -> RigidBody:
        ...

    @abstractmethod
    def update(self, dt: float) -> None:
        ...


class Bullets(ABC):
    @property
    @abstractmethod
    def bullet_was_spawned(self) -> OnEventSubscriber[Bullet, None]:
        ...

    @property
    @abstractmethod
    def bullet_was_deleted(self) -> OnEventSubscriber[Bullet, None]:
        ...

    @abstractmethod
    def spawn(self, position: Vector2, direction: Vector2) -> Bullet:
        ...

    @abstractmethod
    def delete(self, bullet: Bullet) -> None:
        ...

    @abstractmethod
    def update(self, dt: float) -> None:
        ...

    @abstractmethod
    def __iter__(self) -> Iterator[Bullet]:
        ...

class Gun(ABC):
    @abstractmethod
    def try_shoot(self, direction: Vector2) -> bool:
        ...
