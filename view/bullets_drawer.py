from pathlib import Path

import arcade as arc
from attrs import frozen, field

from mathematics.vector import Vector2Int
from model.protocols import Bullets, Bullet
from view.sprite import Sprite

SPRITES_FOLDER = Path("data") / "sprites"

BULLET_SHAPE = Vector2Int.ones() * 30
BULLET_SPRITE = (Sprite.load_raw_image(SPRITES_FOLDER / "shuriken.png")
                 .reshape(BULLET_SHAPE)
                 .with_pivot_from_ratios(.5, .5))

@frozen
class BulletsDrawer:
    @classmethod
    def make(cls, bullets: Bullets) -> "BulletsDrawer":
        self = cls(bullets)
        bullets.bullet_was_spawned.subscribe(self._on_bullet_was_spawned)
        bullets.bullet_was_deleted.subscribe(self._on_bullet_was_deleted)
        return self

    _bullets: Bullets
    _pool: list[arc.Sprite] = field(factory=list)
    _sprite_of: dict[Bullet, arc.Sprite] = field(factory=dict)
    _sprite_list: arc.SpriteList = arc.SpriteList()

    def draw(self) -> None:
        for bullet in self._bullets:
            self._sprite_of[bullet].angle += 5
            self._sprite_of[bullet].position = bullet.rigid_body.position

        self._sprite_list.draw()

    def _on_bullet_was_spawned(self, bullet: Bullet) -> None:
        sprite = self._get_sprite()
        self._sprite_of[bullet] = sprite

        sprite.visible = True
        sprite.position = bullet.rigid_body.position
        sprite.size = BULLET_SHAPE.tuple

    def _get_sprite(self) -> arc.Sprite:
        if self._pool:
            return self._pool.pop()

        sprite = arc.Sprite(BULLET_SPRITE.get())
        self._sprite_list.append(sprite)
        return sprite

    def _on_bullet_was_deleted(self, bullet: Bullet) -> None:
        sprite = self._sprite_of.pop(bullet)
        sprite.visible = False
        self._pool.append(sprite)
