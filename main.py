from mathematics.vector import Vector2Int, Vector2
from model.board import Board
from view.window import Window

UPS = 60
TITLE = "Смута"
IS_FULLSCREEN = False
SCREEN_SHAPE = Vector2Int(1280, 720)


def main() -> None:
    # window = Window(UPS, IS_FULLSCREEN, TITLE, SCREEN_SHAPE)
    # window.run()

    board = Board.make(Vector2Int(3, 3), mines_ratio=.67)
    print(*map(board.at, board), sep="\n")


if __name__ == '__main__':
    main()
