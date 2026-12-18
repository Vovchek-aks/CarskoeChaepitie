from absorb import absorb
from mathematics.vector import Vector2Int, Vector2
from model.board import Board
from model.cell_opener import CellOpener
from view.drawer import Drawer
from view.under_cursor_coord_getter import UnderCursorCoordGetter
from view.window import Window

UPS = 60
TITLE = "Смута"
IS_FULLSCREEN = False
SCREEN_SHAPE = Vector2Int(800, 900)


def main() -> None:
    window = Window(UPS, IS_FULLSCREEN, TITLE, SCREEN_SHAPE)

    board = Board.make(Vector2Int(8, 8), mines_ratio=.2)

    coord_getter = UnderCursorCoordGetter(SCREEN_SHAPE, board.shape)
    cell_opener = CellOpener(board)
    window.click_was_made.subscribe(lambda click:
                                    absorb(cell_opener.try_open_at(coord_getter.get(click.screen_position))))

    drawer = Drawer.make(SCREEN_SHAPE, board, cell_opener)
    window.draw_event.subscribe(drawer.draw)

    window.run()


if __name__ == '__main__':
    main()
