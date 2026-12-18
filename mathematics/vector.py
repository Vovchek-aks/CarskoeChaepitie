from typing import Iterator

from attrs import frozen


@frozen(hash=True)
class Vector2:
    @classmethod
    def zero(cls) -> "Vector2":
        return cls(0, 0)

    @classmethod
    def right(cls) -> "Vector2":
        return cls(1, 0)

    @classmethod
    def up(cls) -> "Vector2":
        return cls(0, 1)

    @classmethod
    def ones(cls) -> "Vector2":
        return cls(1, 1)

    _x: float
    _y: float

    @property
    def x(self) -> float:
        return self._x

    @property
    def y(self) -> float:
        return self._y

    @property
    def l(self) -> float:
        return self._x

    @property
    def r(self) -> float:
        return self._y

    @property
    def inverse(self) -> "Vector2":
        return self * -1

    @property
    def normalized(self) -> "Vector2":
        return self * (1 / self.length)

    @property
    def length(self) -> float:
        return (self.x ** 2 + self.y ** 2) ** .5

    @property
    def tuple(self) -> tuple[float, float]:
        return self.x, self.y

    def with_x(self, x: float) -> "Vector2":
        return type(self)(x, self.y)

    def with_y(self, y: float) -> "Vector2":
        return type(self)(self.x, y)

    def __add__(self, other: "Vector2 | float") -> "Vector2":
        if isinstance(other, float):
            return self + Vector2.ones() * other

        return type(self)(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vector2") -> "Vector2":
        return self + -other

    def __mul__(self, number: float) -> "Vector2":
        return type(self)(self.x * number, self.y * number)

    def __truediv__(self, number: float) -> "Vector2":
        return self * (1 / number)

    def __neg__(self) -> "Vector2":
        return self.inverse

    def __bool__(self) -> bool:
        return bool(self.x or self.y)

    def __iter__(self) -> Iterator[float]:
        return iter(self.tuple)

    def __getitem__(self, item: int) -> float:
        return self.tuple[item]


@frozen(hash=True)
class Vector2Int:
    @classmethod
    def zero(cls) -> "Vector2Int":
        return cls(0, 0)

    @classmethod
    def right(cls) -> "Vector2Int":
        return cls(1, 0)

    @classmethod
    def up(cls) -> "Vector2Int":
        return cls(0, 1)

    @classmethod
    def ones(cls) -> "Vector2Int":
        return cls(1, 1)

    @classmethod
    def from_tuple(cls, xy: tuple[int, int]) -> "Vector2Int":
        return cls(*xy)

    @classmethod
    def from_vector2(cls, vector: Vector2, *, strict: bool = True) -> "Vector2Int":
        x = vector.x
        y = vector.y

        if strict and not (x.is_integer() and y.is_integer()):
            raise ValueError("Strict mode requires integer values.")

        return cls(int(x), int(y))

    _x: int
    _y: int

    @property
    def x(self) -> int:
        return self._x

    @property
    def y(self) -> int:
        return self._y

    @property
    def inverse(self) -> "Vector2Int":
        return self * -1

    @property
    def length(self) -> float:
        return (self.x ** 2 + self.y ** 2) ** .5

    @property
    def tuple(self) -> tuple[int, int]:
        return self.x, self.y

    @property
    def as_vector2(self) -> Vector2:
        return Vector2(*self.tuple)

    def scale_rounded(self, ratio: float) -> "Vector2Int":
        return type(self).from_vector2(self.as_vector2 * ratio, strict=False)

    def with_x(self, x: int) -> "Vector2Int":
        return type(self)(x, self.y)

    def with_y(self, y: int) -> "Vector2Int":
        return type(self)(self.x, y)

    def __bool__(self) -> bool:
        return bool(self.x or self.y)

    def __add__(self, other: "Vector2Int") -> "Vector2Int":
        return type(self)(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vector2Int") -> "Vector2Int":
        return self + -other

    def __mul__(self, number: int) -> "Vector2Int":
        return type(self)(self.x * number, self.y * number)

    def __neg__(self) -> "Vector2Int":
        return self.inverse
