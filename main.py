from mathematics.vector import Vector2Int, Vector2
from model.colobok import Colobok
from view.colobok_direction_inputer import ColobokDirectionInputer
from view.drawer import Drawer
from view.window import Window

UPS = 60
TITLE = "Смута"
IS_FULLSCREEN = False
SCREEN_SHAPE = Vector2Int(1280, 720)


def main() -> None:
    colobok = Colobok(Vector2(100, 100), Vector2(200, 0))

    window = Window(UPS, IS_FULLSCREEN, TITLE, SCREEN_SHAPE)

    window.update_started.subscribe(colobok.update)
    ColobokDirectionInputer.make(window, colobok)

    drawer = Drawer(SCREEN_SHAPE)
    window.draw_event.subscribe(lambda: drawer.draw(colobok))

    window.run()


if __name__ == '__main__':
    main()
