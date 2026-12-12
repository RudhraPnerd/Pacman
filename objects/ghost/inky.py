from objects.ghost.ghost import Ghost
from objects.grid import DIRECTION_VECTORS

class Inky(Ghost):
    def chase_target(self, pacman, blinky=None):
        if blinky is None:
            return pacman.tile()

        px, py = pacman.tile()
        dx, dy = DIRECTION_VECTORS[pacman.direction]
        ahead = (px + dx * 2, py + dy * 2)

        bx, by = blinky.tile()
        target_col = ahead[0] + (ahead[0] - bx)
        target_row = ahead[1] + (ahead[1] - by)
        return target_col, target_row