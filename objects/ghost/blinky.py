from objects.ghost.ghost import Ghost

class Blinky(Ghost):
    def chase_target(self, pacman, blinky=None):
        return pacman.tile()