from pathlib import Path

from view.sprite import Sprite

_SPRITES = Path("data") / "sprites"


def load_alexander() -> Sprite:
    return Sprite.load_raw_image(_SPRITES / "alexander.png")
