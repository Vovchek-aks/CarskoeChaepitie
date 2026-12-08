import math
from collections import defaultdict

from attrs import frozen, field
import arcade as arc

from view.sprite import Sprite

SpriteList = arc.sprite_list.SpriteList

DEFAULT_COUNT = 0


@frozen
class SpritesPool:
    _pool: dict[arc.Texture, list[arc.Sprite]] = field(init=False, factory=lambda: defaultdict(list))
    _sprite_list: SpriteList = field(init=False, factory=lambda: SpriteList(capacity=1_000))

    @property
    def sprite_list(self) -> SpriteList:
        return self._sprite_list

    def get(self, sprite: Sprite) -> arc.Sprite:
        texture = sprite.get()
        if self._pool[texture]:
            return self._pool[texture].pop()

        arc_sprite = arc.Sprite(texture)
        self._sprite_list.append(arc_sprite)
        return arc_sprite

    def release(self, arc_sprite: arc.Sprite, *, return_to_pool=True) -> None:
        if not return_to_pool:
            self._sprite_list.remove(arc_sprite)
            return

        arc_sprite.visible = False
        self._pool[arc_sprite.texture].append(arc_sprite)
