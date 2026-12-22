from mathematics.vector import Vector2Int, Vector2
from model.alexander import Alexander
from model.gravity import Gravity
from model.platform import Platform
from view.drawer import Drawer
from view.window import Window

UPS = 60
TITLE = "Смута"
IS_FULLSCREEN = False
SCREEN_SHAPE = Vector2Int(1280, 720)


def main() -> None:
    window = Window(UPS, IS_FULLSCREEN, TITLE, SCREEN_SHAPE)

    platforms = [
        Platform.make(position=Vector2(100, 50),
                      shape=Vector2(SCREEN_SHAPE.x - 200, 50))
    ]

    alexander = Alexander.make(position=Vector2(500, 500),
                               shape=Vector2(100, 100),
                               get_platforms=lambda: platforms)
    window.update_started.subscribe(alexander.update)

    gravity = Gravity([alexander.rigid_body], -1_000 * Vector2.up())
    window.update_started.subscribe(gravity.update)

    drawer = Drawer.make(SCREEN_SHAPE, alexander, lambda: platforms)
    window.draw_event.subscribe(drawer.draw)

    window.run()


if __name__ == '__main__':
    main()
