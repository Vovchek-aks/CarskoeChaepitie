from pathlib import Path

from view.sprite import Sprite

_SPRITES = Path("data") / "sprites"


def get_mine() -> Sprite:
    return Sprite.load_raw_image(_SPRITES / "mine.png")


def get_closed() -> Sprite:
    return Sprite.load_raw_image(_SPRITES / "closed.png")
