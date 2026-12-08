from pathlib import Path

import arcade as arc
from PIL import Image
from attrs import frozen

from mathematics.vector import Vector2Int, Vector2
from view.color import Color


@frozen
class Sprite:
    @classmethod
    def load_raw_image(cls, path: Path | str, pivot: Vector2Int = Vector2Int.zero()) -> "Sprite":
        path = Path(path)
        assert path.exists()

        image = arc.load_texture(path)
        return cls(image, Vector2Int(*image.size), pivot)

    _image: arc.Texture
    _shape: Vector2Int
    _pivot: Vector2Int = Vector2Int.zero()

    @property
    def shape(self) -> Vector2Int:
        return self._shape

    @property
    def pivot(self) -> Vector2Int:
        return self._pivot

    def copy(self,
             *,
             image:arc.Texture | None = None,
             shape:Vector2Int | None = None,
             pivot:Vector2Int | None = None) -> "Sprite":
        return type(self)(image or self._image,
                          shape or self._shape,
                          pivot or self._pivot)

    def get(self) -> arc.Texture:
        return self._image

    def rotate(self, angle: float) -> "Sprite":
        image = self._image.image
        image = image.rotate(angle)
        return self.copy(image=arc.Texture(image))

    def blit_at(self, position: Vector2) -> None:
        screen_position = position - self._pivot.as_vector2
        arc.draw_texture_rect(self._image, arc.rect.XYWH(*screen_position,
                                                         *self.shape.tuple,
                                                         anchor=Vector2.zero()))

    def with_pivot(self, pivot: Vector2Int) -> "Sprite":
        return self.copy(pivot=pivot)

    def with_pivot_from_ratios(self, ratio_x: float, ratio_y: float) -> "Sprite":
        pivot_x = int(self.shape.x * ratio_x)
        pivot_y = int(self.shape.y * ratio_y)
        pivot = Vector2Int(pivot_x, pivot_y)

        return self.copy(pivot=pivot)

    def reshape(self, shape: Vector2Int) -> "Sprite":
        assert shape

        pivot_x = int(self._pivot.x * (shape.x / self.shape.x))
        pivot_y = int(self._pivot.y * (shape.y / self.shape.y))
        pivot = Vector2Int(pivot_x, pivot_y)

        return self.copy(shape=shape, pivot=pivot)

    def resize(self, ratio: float) -> "Sprite":
        shape = self.shape.scale_rounded(ratio)
        return self.reshape(shape)

    def colored_in(self, color: Color) -> "Sprite":
        r, g, b, a = self._image.image.split()
        r = r.point(lambda i: i * round(color.r) // 255)
        g = g.point(lambda i: i * round(color.g) // 255)
        b = b.point(lambda i: i * round(color.b) // 255)
        a = a.point(lambda i: i * round(color.a) // 255)
        texture = arc.Texture(Image.merge("RGBA", (r, g, b, a)))

        return self.copy(image=texture)