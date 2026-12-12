import pygame
from helpers.load.types.customization_catalogs.theme.load_theme_catalog import load_theme_catalog
from ui.homescreen.button import Button
from ui.fonts import load_font

class ThemeScreen:
    def __init__(self, configs, save_data):
        self.save = save_data
        self.sw = configs["screen_width"]
        self.sh = configs["screen_height"]
        self.center_x = self.sw // 2
        self.title_font = load_font(configs["font_file"], 32)
        self.font = load_font(configs["font_file"], 16)
        self.small_font = load_font(configs["font_file"], 12)
        self.catalog = load_theme_catalog()
        self.back_btn = Button(
            (self.center_x - 100, self.sh - 80, 200, 45),
            "BACK",
            self.font,
            color=(100, 40, 40),
            hover_color=(160, 50, 50)
        )
        self.action = None
        self.card_rects = {}

    def handle_event(self, event):
        self.action = None
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_pos = event.pos
            if self.back_btn.is_clicked(mouse_pos, True):
                self.action = "back"
                return

            for theme_id, rect in self.card_rects.items():
                if rect.collidepoint(mouse_pos):
                    self._click_theme(theme_id)
                    return

    def _click_theme(self, theme_id):
        data = self.save.get_themes()
        owned = data["owned"]
        selected = data["selected"]

        if theme_id not in owned:
            cost = self.catalog[theme_id]["cost"]
            if cost == 0 or self.save.spend_coins(cost):
                self.save.own_theme(theme_id)
                self.save.select_theme(theme_id)
            return

        if theme_id != selected:
            self.save.select_theme(theme_id)

    def update(self, mouse_pos):
        self.back_btn.update(mouse_pos)

    def draw(self, screen):
        screen.fill((10, 10, 25))
        title = self.title_font.render("THEMES", True, (255, 255, 0))
        screen.blit(title, title.get_rect(center=(self.center_x, 45)))
        coins = self.small_font.render(f"Coins: {self.save.coins}", True, (255, 215, 0))
        screen.blit(coins, (40, 25))
        data = self.save.get_themes()
        owned = data["owned"]
        selected = data["selected"]
        self.card_rects = {}
        card_w, card_h = 280, 90
        gap_x, gap_y = 30, 20
        start_x = self.center_x - (2 * card_w + gap_x) // 2
        start_y = 100
        themes = list(self.catalog.items())
        for i, (theme_id, info) in enumerate(themes):
            row = i // 2
            col = i % 2
            x = start_x + col * (card_w + gap_x)
            y = start_y + row * (card_h + gap_y)
            rect = pygame.Rect(x, y, card_w, card_h)
            self.card_rects[theme_id] = rect
            is_owned = theme_id in owned
            is_selected = theme_id == selected
            if is_selected:
                bg = (30, 80, 30)
                border = (80, 255, 80)

            elif is_owned:
                bg = (30, 30, 60)
                border = (100, 100, 200)

            else:
                bg = (40, 25, 25)
                border = (140, 60, 60)

            pygame.draw.rect(screen, bg, rect, border_radius=10)
            pygame.draw.rect(screen, border, rect, width=3, border_radius=10)
            preview_rect = pygame.Rect(x + 12, y + 12, 50, 50)
            pygame.draw.rect(screen, info["wall"], preview_rect, border_radius=6)
            pygame.draw.rect(screen, info["pellet"],(preview_rect.x + 8, preview_rect.y + 8, 12, 12))
            pygame.draw.rect(screen, (255, 255, 255), preview_rect, width=1, border_radius=6)
            name = self.font.render(info["name"], True, (255, 255, 255))
            screen.blit(name, (x + 75, y + 15))
            desc = self.small_font.render(info["description"], True, (180, 180, 180))
            screen.blit(desc, (x + 75, y + 40))
            if not is_owned:
                cost_text = self.small_font.render(f"{info['cost']} coins", True, (255, 215, 0))
                screen.blit(cost_text, (x + 75, y + 62))

            elif is_selected:
                tag = self.small_font.render("SELECTED", True, (100, 255, 100))
                screen.blit(tag, (x + 75, y + 62))

            else:
                tag = self.small_font.render("OWNED", True, (150, 150, 255))
                screen.blit(tag, (x + 75, y + 62))

        self.back_btn.draw(screen)