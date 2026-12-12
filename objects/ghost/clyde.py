from objects.ghost.ghost import Ghost

class Clyde(Ghost):
    def chase_target(self, pacman, blinky=None):
        px, py = pacman.tile()
        gx, gy = self.tile()
        distance_sq = (px - gx) ** 2 + (py - gy) ** 2

        if distance_sq > 8 * 8:
            return px, py
        return 0, 30