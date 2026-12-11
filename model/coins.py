from typing import Iterator

from attrs import frozen, field

import model.protocols as proto
from model.coin import Coin
from mathematics.vector import Vector2
from observer import Event, OnEventSubscriber


@frozen
class Coins:
    @property
    def coin_was_spawned(self) -> OnEventSubscriber[Coin, None]:
        ...

    @property
    def coin_was_deleted(self) -> OnEventSubscriber[Coin, None]:
        ...

    def spawn(self, position: Vector2, worth: int) -> Coin:
        ...

    def delete(self, coin: Coin) -> None:
        ...

    def update(self, dt: float) -> None:
        ... # ???

    def __iter__(self) -> Iterator[Coin]:
        ...

