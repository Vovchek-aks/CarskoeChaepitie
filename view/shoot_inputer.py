from attrs import frozen
import arcade as arc

from model.protocols import Colobok
from view.window import Window


@frozen
class ColobokShootInputer:
    @classmethod
    def make(cls, window: Window, colobok: Colobok) -> "ColobokShootInputer":
        self = cls(window, colobok)
        window.update_started.subscribe(self._update)
        return self

    _window: Window
    _colobok: Colobok

    def _update(self, _: float) -> None:
        if arc.MOUSE_BUTTON_LEFT not in self._window.pressed_keys:
            return

        delta = (self._window.mouse_position
                 - self._colobok.rigid_body.position)
        if not delta:
            return

        self._colobok.gun.try_shoot(delta.normalized)
