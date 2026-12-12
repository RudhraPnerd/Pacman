import pygame
from pathlib import Path
import json
from ui.homescreen.button import Button
from ui.fonts import load_font

def load_shop_catalog():
    path = Path(__file__).resolve().parent.parent.parent / "shop" / "catalog.json"
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

class ShopScreen:
    def __init__(self, configs, save_data):
        self.save = save_data
        self.sw = configs["screen_width"]
        self.sh = configs["screen_height"]
        self.center_x = self.sw // 2
        self.title_font = load_font(configs["font_file"], 32)
        self.font = load_font(configs["font_file"], 16)
        self.small_font = load_font(configs["font_file"], 12)
        self.catalog = load_shop_catalog()
        self.current_tab = "skins"
        self.skins_tab = Button((self.center_x - 160, 90, 140, 40), "SKINS", self.font)
        self.trails_tab = Button((self.center_x + 20, 90, 140, 40), "TRAILS", self.font)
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

            if self.skins_tab.is_clicked(mouse_pos, True):
                self.current_tab = "skins"
                return

            if self.trails_tab.is_clicked(mouse_pos, True):
                self.current_tab = "trails"
                return

            for item_id, rect in self.card_rects.items():
                if rect.collidepoint(mouse_pos):
                    self._click_item(item_id)
                    return

    def _click_item(self, item_id):
        data = self.save.get_cosmetics()
        if self.current_tab == "skins":
            owned = data["owned_skins"]
            cost = self.catalog["skins"][item_id]["cost"]
            if item_id not in owned:
                if cost == 0 or self.save.spend_coins(cost):
                    self.save.own_skin(item_id)
                    self.save.select_skin(item_id)
            else:
                self.save.select_skin(item_id)

        else:
            owned = data["owned_trails"]
            cost = self.catalog["trails"][item_id]["cost"]
            if item_id not in owned:
                if cost == 0 or self.save.spend_coins(cost):
                    self.save.own_trail(item_id)
                    self.save.select_trail(item_id)

            else:
                self.save.select_trail(item_id)

    def update(self, mouse_pos):
        self.back_btn.update(mouse_pos)
        self.skins_tab.update(mouse_pos)
        self.trails_tab.update(mouse_pos)

    def draw(self, screen):
        screen.fill((10, 10, 25))
        title = self.title_font.render("SHOP", True, (255, 255, 0))
        screen.blit(title, title.get_rect(center=(self.center_x, 45)))
        coins = self.small_font.render(f"Coins: {self.save.coins}", True, (255, 215, 0))
        screen.blit(coins, (40, 25))
        self.skins_tab.color = (0, 120, 0) if self.current_tab == "skins" else (40, 40, 80)
        self.trails_tab.color = (0, 120, 0) if self.current_tab == "trails" else (40, 40, 80)
        self.skins_tab.draw(screen)
        self.trails_tab.draw(screen)
        data = self.save.get_cosmetics()
        self.card_rects = {}
        if self.current_tab == "skins":
            items = self.catalog["skins"]
            owned = data["owned_skins"]
            selected = data["selected_skin"]

        else:
            items = self.catalog["trails"]
            owned = data["owned_trails"]
            selected = data["selected_trail"]

        card_w, card_h = 280, 85
        gap_x, gap_y = 25, 18
        start_x = self.center_x - (2 * card_w + gap_x) // 2
        start_y = 150
        for i, (item_id, info) in enumerate(items.items()):
            row = i // 2
            col = i % 2
            x = start_x + col * (card_w + gap_x)
            y = start_y + row * (card_h + gap_y)
            rect = pygame.Rect(x, y, card_w, card_h)
            self.card_rects[item_id] = rect
            is_owned = item_id in owned
            is_selected = item_id == selected
            if is_selected:
                bg, border = (30, 80, 30), (80, 255, 80)

            elif is_owned:
                bg, border = (30, 30, 60), (100, 100, 200)

            else:
                bg, border = (40, 25, 25), (140, 60, 60)

            pygame.draw.rect(screen, bg, rect, border_radius=10)
            pygame.draw.rect(screen, border, rect, width=3, border_radius=10)
            if self.current_tab == "skins" and "color" in info:
                preview = pygame.Rect(x + 15, y + 18, 45, 45)
                pygame.draw.circle(screen, info["color"], preview.center, 22)
                pygame.draw.circle(screen, (255, 255, 255), preview.center, 22, 2)

            name = self.font.render(info["name"], True, (255, 255, 255))
            desc = self.small_font.render(info["description"], True, (180, 180, 180))
            text_x = x + 75 if self.current_tab == "skins" else x + 20
            screen.blit(name, (text_x, y + 15))
            screen.blit(desc, (text_x, y + 40))
            if not is_owned:
                cost = self.small_font.render(f"{info['cost']} coins", True, (255, 215, 0))
                screen.blit(cost, (text_x, y + 60))

            elif is_selected:
                tag = self.small_font.render("SELECTED", True, (100, 255, 100))
                screen.blit(tag, (text_x, y + 60))

            else:
                tag = self.small_font.render("OWNED", True, (150, 150, 255))
                screen.blit(tag, (text_x, y + 60))

        self.back_btn.draw(screen)