from ui.hud.card import Card, LABEL_SIZE, PADDING

ICON_SIZE = 18
ICON_GAP = 6

class LivesCard(Card):
    label = "LIVES"
    accent = (255, 221, 0)
    def __init__(self, rect, font_file, icon, value):
        self.icon = icon
        super().__init__(rect, font_file, value)

    def set_value(self, value):
        self.value = value

    def draw(self, screen):
        x, y = self.rect.topleft
        screen.blit(self.background, (x, y))
        screen.blit(self.label_image, (x + PADDING, y + PADDING))
        icon_y = y + PADDING + LABEL_SIZE + 8
        for i in range(self.value):
            screen.blit(self.icon, (x + PADDING + i * (ICON_SIZE + ICON_GAP), icon_y))