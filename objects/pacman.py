import pygame
import math
from objects.grid import DIRECTION_VECTORS, OPPOSITE, blocked
from objects.spritesheet import get_tile, load_spritesheet

DEATH_ROW = 4
DEATH_FRAME_COUNT = 8
ANIMATION_ORDER = [0, 1, 2, 1]
KEY_TO_DIRECTION = {
    pygame.K_RIGHT: "right",
    pygame.K_LEFT: "left",
    pygame.K_UP: "up",
    pygame.K_DOWN: "down",
}
class Pacman:
    def __init__(self, configs):
        self.tile_size = configs["tile_size"]
        self.speed = configs["pacman_speed"]
        self.frames_per_step = configs["pacman_animation_frames_per_step"]
        self.death_frames_per_step = configs["death_animation_frames_per_step"]
        self.death_animation_frames = DEATH_FRAME_COUNT * self.death_frames_per_step
        self.start_x = 14 * self.tile_size
        self.start_y = 23.5 * self.tile_size
        self.color = (255, 255, 0)
        self.trail_type = "none"
        self.trail = []
        self.max_trail_length = 12
        self._load_frames(configs["spritesheet_file"])
        self.reset()

    def _load_frames(self, filename):
        sheet = load_spritesheet(filename)
        size = self.tile_size
        self.death_frames = [get_tile(sheet, col, DEATH_ROW, size) for col in range(DEATH_FRAME_COUNT)]

    def set_cosmetics(self, color, trail_type):
        self.color = color
        self.trail_type = trail_type
        self.trail.clear()

    def reset(self):
        self.x = self.start_x
        self.y = self.start_y
        self.direction = "left"
        self.desired_direction = None
        self.moving = False
        self.frame_counter = 0
        self.trail.clear()

    def tile(self):
        return int(self.x // self.tile_size), int(self.y // self.tile_size)

    def at_tile_center(self):
        half = self.tile_size / 2
        return self.x % self.tile_size == half and self.y % self.tile_size == half

    def handle_input(self):
        keys = pygame.key.get_pressed()
        for key, direction in KEY_TO_DIRECTION.items():
            if keys[key]:
                self.desired_direction = direction

    def update(self, maze):
        self.handle_input()
        wants = self.desired_direction
        if wants == OPPOSITE[self.direction]:
            self.direction = wants
            self.moving = True

        if self.at_tile_center():
            col, row = self.tile()
            if wants and not blocked(maze, col, row, wants):
                self.direction = wants
                self.moving = True

            if blocked(maze, col, row, self.direction):
                self.moving = False

        elif not self.moving and wants == self.direction:
            self.moving = True

        if self.moving:
            dx, dy = DIRECTION_VECTORS[self.direction]
            self.x += dx * self.speed
            self.y += dy * self.speed
            self.frame_counter += 1
            if self.trail_type != "none":
                self.trail.append((self.x, self.y))
                if len(self.trail) > self.max_trail_length:
                    self.trail.pop(0)

        width = len(maze[0]) * self.tile_size
        if self.x < -self.tile_size / 2:
            self.x = width + self.tile_size / 2

        elif self.x > width + self.tile_size / 2:
            self.x = -self.tile_size / 2

    def draw(self, screen):
        self._draw_trail(screen)
        self._draw_colored(screen)

    def _draw_trail(self, screen):
        if self.trail_type == "none" or not self.trail:
            return

        length = len(self.trail)
        for i, (tx, ty) in enumerate(self.trail):
            progress = i / max(1, length - 1)
            alpha = int(180 * progress)
            radius = int(self.tile_size * 0.25 * progress) + 2
            if self.trail_type == "ghost":
                color = (*self.color, alpha)
                s = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
                pygame.draw.circle(s, color, (radius, radius), radius)
                screen.blit(s, (tx - radius, ty - radius))

            elif self.trail_type == "sparkle":
                if i % 2 == 0:
                    color = (255, 255, 200, alpha)
                    s = pygame.Surface((6, 6), pygame.SRCALPHA)
                    pygame.draw.circle(s, color, (3, 3), 3)
                    screen.blit(s, (tx - 3, ty - 3))

    def _draw_colored(self, screen):
        radius = self.tile_size // 2 - 2
        center = (int(self.x), int(self.y))
        step = (self.frame_counter // self.frames_per_step) % len(ANIMATION_ORDER)
        mouth_open = ANIMATION_ORDER[step]
        if self.direction == "right":
            start_angle = 30 - mouth_open * 15
            end_angle = 330 + mouth_open * 15

        elif self.direction == "left":
            start_angle = 210 - mouth_open * 15
            end_angle = 150 + mouth_open * 15

        elif self.direction == "up":
            start_angle = 120 - mouth_open * 15
            end_angle = 60 + mouth_open * 15

        else:
            start_angle = 300 - mouth_open * 15
            end_angle = 240 + mouth_open * 15

        pygame.draw.circle(screen, self.color, center, radius)
        if mouth_open > 0:
            points = [center]
            for angle in range(int(start_angle), int(end_angle) + 1, 5):
                rad = math.radians(angle)
                points.append((
                    center[0] + radius * math.cos(rad),
                    center[1] - radius * math.sin(rad)
                ))
            if len(points) > 2:
                pygame.draw.polygon(screen, (0, 0, 0), points)

    def draw_death(self, screen, frames_elapsed):
        step = frames_elapsed // self.death_frames_per_step
        if step >= len(self.death_frames):
            return

        image = self.death_frames[step]
        screen.blit(image, image.get_rect(center=(self.x, self.y)))