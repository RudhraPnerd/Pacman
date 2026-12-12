import pygame
from ui.fonts import load_font

LABEL_SIZE = 8
VALUE_SIZE = 16
PADDING = 12
RADIUS = 10
BACKGROUND = (0, 0, 0, 190)
LABEL_COLOR = (170, 170, 190)

class Card:
    label = "CARD"
    accent = (255, 255, 255)
    def __init__(self, rect, font_file, value=0):
        self.rect = pygame.Rect(rect)
        label_font = load_font(font_file, LABEL_SIZE)
        self.value_font = load_font(font_file, VALUE_SIZE)
        self.background = self._build_background()
        self.label_image = label_font.render(self.label, False, LABEL_COLOR)
        self.value = None
        self.value_image = None
        self.set_value(value)

    def _build_background(self):
        surface = pygame.Surface(self.rect.size, pygame.SRCALPHA)
        box = surface.get_rect()
        pygame.draw.rect(surface, BACKGROUND, box, border_radius=RADIUS)
        pygame.draw.rect(surface, (*self.accent, 200), box, width=2, border_radius=RADIUS)
        self.decorate(surface)
        return surface

    def decorate(self, surface):
        """Hook for subclasses that want to draw extra things on the card."""

    def format_value(self, value):
        return f"{value:,}"

    def set_value(self, value):
        if value == self.value:
            return

        self.value = value
        text = self.format_value(value)
        self.value_image = self.value_font.render(text, False, self.accent)

    def draw(self, screen):
        x, y = self.rect.topleft
        screen.blit(self.background, (x, y))
        screen.blit(self.label_image, (x + PADDING, y + PADDING))
        screen.blit(self.value_image, (x + PADDING, y + PADDING + LABEL_SIZE + 8))

def row_layout(screen_width, count, height=56, margin=12, gap=12):
    width = (screen_width - 2 * margin - gap * (count - 1)) // count
    return [pygame.Rect(margin + i * (width + gap), margin, width, height) for i in range(count)]