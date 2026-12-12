from objects.ghost.ghost import Ghost
from objects.grid import DIRECTION_VECTORS

class Pinky(Ghost):
    def chase_target(self, pacman, blinky=None):
        col, row = pacman.tile()
        dx, dy = DIRECTION_VECTORS[pacman.direction]
        return col + dx * 4, row + dy * 4