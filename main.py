from mathematics.vector import Vector2Int, Vector2
from model.bullets import Bullets
from model.colobok import Colobok
from view.bullets_drawer import BulletsDrawer
from view.movable_direction_inputer import RigidBodyDirectionInputer
from view.drawer import Drawer
from view.shoot_inputer import ColobokShootInputer
from view.window import Window

UPS = 60
TITLE = "Смута"
IS_FULLSCREEN = False
SCREEN_SHAPE = Vector2Int(1280, 720)


def main() -> None:
    window = Window(UPS, IS_FULLSCREEN, TITLE, SCREEN_SHAPE)

    bullets = Bullets()
    window.update_started.subscribe(bullets.update)

    colobok = Colobok.make(bullets,
                           position=Vector2(100, 100),
                           speed=300,
                           shooting_cooldown=.1)
    window.update_started.subscribe(colobok.update)
    RigidBodyDirectionInputer.make(window, colobok.rigid_body)
    ColobokShootInputer.make(window, colobok)

    drawer = Drawer(SCREEN_SHAPE, BulletsDrawer.make(bullets))
    window.draw_event.subscribe(lambda: drawer.draw(colobok))

    window.run()


if __name__ == '__main__':
    main()
