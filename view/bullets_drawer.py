from pathlib import Path

import arcade as arc
from attrs import frozen, field

from mathematics.vector import Vector2Int
from model.protocols import Bullets, Bullet
from view.sprite import Sprite
from view.sprites_pool import SpritesPool

SPRITES_FOLDER = Path("data") / "sprites"

BULLET_SHAPE = Vector2Int.ones() * 30
BULLET_SPRITE = (Sprite.load_raw_image(SPRITES_FOLDER / "shuriken.png")
                 .reshape(BULLET_SHAPE)
                 .with_pivot_from_ratios(.5, .5))

@frozen
class BulletsDrawer:
    @classmethod
    def make(cls, bullets: Bullets, pool: SpritesPool) -> "BulletsDrawer":
        self = cls(bullets, pool)
        bullets.bullet_was_spawned.subscribe(self._on_bullet_was_spawned)
        bullets.bullet_was_deleted.subscribe(self._on_bullet_was_deleted)
        return self

    _bullets: Bullets
    _pool: SpritesPool
    _sprite_of: dict[Bullet, arc.Sprite] = field(factory=dict)

    def update_sprites(self) -> None:
        for bullet in self._bullets:
            self._sprite_of[bullet].angle += 5
            self._sprite_of[bullet].position = bullet.rigid_body.position

    def _on_bullet_was_spawned(self, bullet: Bullet) -> None:
        sprite = self._pool.get(BULLET_SPRITE)
        self._sprite_of[bullet] = sprite

        sprite.visible = True
        sprite.position = bullet.rigid_body.position
        sprite.size = BULLET_SHAPE.tuple

    def _on_bullet_was_deleted(self, bullet: Bullet) -> None:
        self._pool.release(self._sprite_of.pop(bullet))
