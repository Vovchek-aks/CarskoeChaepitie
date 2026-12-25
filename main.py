from mathematics.vector import Vector2Int, Vector2
from model.alexander import Alexander
from model.gravity import Gravity
from model.platform import Platform
from view.alexander_inputer import AlexanderInputer
from view.drawer import Drawer
from view.window import Window

UPS = 60
TITLE = "Смута"
IS_FULLSCREEN = False
SCREEN_SHAPE = Vector2Int(1280, 720)
GRAVITY = -1_000 * Vector2.up()


def main() -> None:
    window = Window(UPS, IS_FULLSCREEN, TITLE, SCREEN_SHAPE)

    platforms = [
        Platform.make(position=Vector2(100, 50),
                      shape=Vector2(SCREEN_SHAPE.x - 700, 50)),
        Platform.make(position=Vector2(100, 250),
                      shape=Vector2(SCREEN_SHAPE.x - 1_000, 50)),
        Platform.make(position=Vector2(800, 250),
                      shape=Vector2(SCREEN_SHAPE.x - 700, 50)),
    ]

    alexander = Alexander.make(position=Vector2(500, 500),
                               shape=Vector2(100, 100),
                               movement_speed=300,
                               jump_height=200,
                               gravity=abs(GRAVITY.y),
                               inputer=AlexanderInputer(window),
                               get_platforms=lambda: platforms)
    window.update_started.subscribe(alexander.update)

    gravity = Gravity([alexander.rigid_body], GRAVITY)
    window.update_started.subscribe(gravity.update)

    drawer = Drawer.make(SCREEN_SHAPE, alexander, lambda: platforms)
    window.draw_event.subscribe(drawer.draw)

    window.run()


if __name__ == '__main__':
    main()
