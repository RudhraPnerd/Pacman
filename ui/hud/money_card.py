import pygame
from ui.hud.card import Card, PADDING

class MoneyCard(Card):
    label = "COINS"
    accent = (255, 184, 82)

    def decorate(self, surface):
        w, h = surface.get_size()
        center = (w - PADDING - 14, h // 2)
        pygame.draw.circle(surface, (255, 200, 40, 255), center, 13)
        pygame.draw.circle(surface, (190, 130, 0, 255), center, 8, width=2)
