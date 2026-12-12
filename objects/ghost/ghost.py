import random
from objects.grid import DIRECTION_VECTORS, OPPOSITE, blocked
from objects.spritesheet import get_tile, load_spritesheet

BODY_ROW = 5
EYES_ROW = 6
GHOST_INDEX = {"blinky": 0, "pinky": 1, "inky": 2, "clyde": 3}
EYES_COL = {"right": 4, "left": 5, "up": 6, "down": 7}
FRIGHTENED_COLS = (0, 1)
FLASH_COLS = (2, 3)
FLASH_PERIOD = 14
PEN_CENTER = (13, 14)
PEN_EXIT_TILE = (13, 11)
PEN_EXIT_ROW = 11
class Ghost:
    def __init__(self, configs, name, x, y, direction="left", release_delay=0):
        self.name = name
        self.tile_size = configs["tile_size"]
        self.speeds = {
            "normal": configs["ghost_speed"],
            "exiting": configs["ghost_speed"],
            "frightened": configs["ghost_frightened_speed"],
            "eaten": configs["ghost_eaten_speed"],
            "house": 1,
        }
        self.frames_per_step = configs["ghost_animation_frames_per_step"]
        self.start_x = x * self.tile_size
        self.start_y = y * self.tile_size
        self.start_direction = direction
        self.release_delay = release_delay
        self._load_frames(configs["spritesheet_file"])
        self.reset()

    def _load_frames(self, filename):
        sheet = load_spritesheet(filename)
        size = self.tile_size
        first_col = GHOST_INDEX[self.name] * 2
        self.body_frames = [get_tile(sheet, first_col + i, BODY_ROW, size) for i in range(2)]
        self.eyes = {d: get_tile(sheet, col, EYES_ROW, size) for d, col in EYES_COL.items()}
        self.frightened_frames = [get_tile(sheet, c, EYES_ROW, size) for c in FRIGHTENED_COLS]
        self.flash_frames = [get_tile(sheet, c, EYES_ROW, size) for c in FLASH_COLS]

    def reset(self):
        self.x = self.start_x
        self.y = self.start_y
        self.direction = self.start_direction
        self.mode = "house"
        self.release_timer = self.release_delay
        self.flashing = False
        self.target = None
        self.frame_counter = 0
        self.bob_direction = 1

    @property
    def deadly(self):
        return self.mode in ("normal", "exiting")

    @property
    def edible(self):
        return self.mode == "frightened"

    def frighten(self):
        if self.mode in ("normal", "exiting"):
            self.direction = OPPOSITE[self.direction]
            self.mode = "frightened"

    def calm_down(self):
        if self.mode == "frightened":
            self.mode = "normal"
            self.flashing = False

    def eat(self):
        self.mode = "eaten"
        self.flashing = False

    def tile(self):
        return int(self.x // self.tile_size), int(self.y // self.tile_size)

    def at_tile_center(self):
        half = self.tile_size / 2
        return self.x % self.tile_size == half and self.y % self.tile_size == half

    def distance_to_next_center(self):
        dx, dy = DIRECTION_VECTORS[self.direction]
        pos = self.x if dx else self.y
        past_center = (pos - self.tile_size / 2) % self.tile_size
        if dx + dy > 0:
            return self.tile_size - past_center

        return past_center if past_center else self.tile_size

    def chase_target(self, pacman, blinky=None):
        return pacman.tile()

    def legal_directions(self, col, row, maze):
        through_door = self.mode in ("eaten", "exiting")
        options = [
            d for d in DIRECTION_VECTORS
            if d != OPPOSITE[self.direction]
            and not blocked(maze, col, row, d, through_door)
        ]
        if not options:
            options = [OPPOSITE[self.direction]]

        return options

    def arrive(self, col, row):
        if self.mode == "eaten" and (col, row) == PEN_CENTER:
            self.mode = "exiting"
            self.direction = "up"

        elif self.mode == "exiting" and row <= PEN_EXIT_ROW:
            self.mode = "normal"

    def choose_direction(self, options, col, row):
        if self.mode == "frightened":
            return random.choice(options)

        if self.mode == "eaten":
            target = PEN_CENTER

        elif self.mode == "exiting":
            target = PEN_EXIT_TILE

        else:
            target = self.target

        if target is None:
            return random.choice(options)

        target_col, target_row = target
        best_direction = None
        best_distance = None
        for direction in ("up", "left", "down", "right"):
            if direction not in options:
                continue

            dx, dy = DIRECTION_VECTORS[direction]
            next_col = col + dx
            next_row = row + dy
            distance = (next_col - target_col) ** 2 + (next_row - target_row) ** 2
            if best_distance is None or distance < best_distance:
                best_direction = direction
                best_distance = distance

        return best_direction

    def update(self, maze, pacman=None, blinky=None):
        if self.mode == "house":
            self.release_timer -= 1
            self.y += self.bob_direction * 0.4
            if abs(self.y - self.start_y) > 5:
                self.bob_direction *= -1

            if self.release_timer <= 0:
                self.mode = "exiting"
                self.direction = "up"
                self.x = PEN_CENTER[0] * self.tile_size + self.tile_size / 2
                self.y = PEN_CENTER[1] * self.tile_size + self.tile_size / 2

            return

        if self.mode == "normal" and pacman is not None:
            self.target = self.chase_target(pacman, blinky)

        remaining = self.speeds.get(self.mode, self.speeds["normal"])
        while remaining > 0:
            if self.at_tile_center():
                col, row = self.tile()
                self.arrive(col, row)
                options = self.legal_directions(col, row, maze)
                self.direction = self.choose_direction(options, col, row)

            step = min(remaining, self.distance_to_next_center())
            dx, dy = DIRECTION_VECTORS[self.direction]
            self.x += dx * step
            self.y += dy * step
            remaining -= step

        self.frame_counter += 1
        width = len(maze[0]) * self.tile_size
        if self.x < -self.tile_size / 2:
            self.x = width + self.tile_size / 2

        elif self.x > width + self.tile_size / 2:
            self.x = -self.tile_size / 2

    def draw(self, screen):
        if self.mode == "eaten":
            image = self.eyes[self.direction]
            screen.blit(image, image.get_rect(center=(self.x, self.y)))
            return

        wiggle = (self.frame_counter // self.frames_per_step) % 2
        if self.mode == "frightened":
            white = self.flashing and (self.frame_counter // FLASH_PERIOD) % 2 == 1
            body = (self.flash_frames if white else self.frightened_frames)[wiggle]
            screen.blit(body, body.get_rect(center=(self.x, self.y)))
            return

        body = self.body_frames[wiggle]
        rect = body.get_rect(center=(self.x, self.y))
        screen.blit(body, rect)
        screen.blit(self.eyes[self.direction], rect)