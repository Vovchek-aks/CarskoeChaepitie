from mathematics.vector import Vector2Int
from view.window import Window

UPS = 60
TITLE = "Смута"
IS_FULLSCREEN = False
SCREEN_SHAPE = Vector2Int(1280, 720)


def main() -> None:
    window = Window(UPS, IS_FULLSCREEN, TITLE, SCREEN_SHAPE)
    window.run()


if __name__ == '__main__':
    main()
