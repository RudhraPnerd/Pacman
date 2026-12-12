import pygame
from ui.homescreen.button import Button
from ui.fonts import load_font
from upgrade import load_catalog

UPGRADES = load_catalog()
class LoadoutScreen:
    def __init__(self, configs, save_data):
        self.save = save_data
        self.sw = configs["screen_width"]
        self.sh = configs["screen_height"]
        self.center_x = self.sw // 2
        self.title_font = load_font(configs["font_file"], 32)
        self.font = load_font(configs["font_file"], 16)
        self.small_font = load_font(configs["font_file"], 12)
        self.back_btn = Button(
            (self.center_x - 100, self.sh - 80, 200, 45),
            "BACK",
            self.font,
            color=(100, 40, 40),
            hover_color=(160, 50, 50)
        )
        self.action = None

    def handle_event(self, event):
        self.action = None
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_pos = event.pos
            if self.back_btn.is_clicked(mouse_pos, True):
                self.action = "back"
                return

            for i, rect in enumerate(self.equipped_rects):
                if rect.collidepoint(mouse_pos):
                    self._click_equipped_slot(i)
                    return

            for upgrade_id, rect in self.owned_rects.items():
                if rect.collidepoint(mouse_pos):
                    self._click_owned(upgrade_id)
                    return

    def _click_owned(self, upgrade_id):
        data = self.save.get_upgrades()
        owned = data["owned"]
        equipped = data["equipped"]
        if upgrade_id not in owned:
            cost = UPGRADES[upgrade_id]["cost"]
            if self.save.spend_coins(cost):
                self.save.own_upgrade(upgrade_id)

            return

        if upgrade_id in equipped:
            slot = equipped.index(upgrade_id)
            self.save.unequip_slot(slot)

        else:
            for i in range(3):
                if equipped[i] is None:
                    self.save.equip_upgrade(upgrade_id, i)
                    break

    def update(self, mouse_pos):
        self.back_btn.update(mouse_pos)

    def draw(self, screen):
        screen.fill((10, 10, 25))
        title = self.title_font.render("LOADOUT", True, (255, 255, 0))
        screen.blit(title, title.get_rect(center=(self.center_x, 50)))
        coins = self.small_font.render(f"Coins: {self.save.coins}", True, (255, 215, 0))
        screen.blit(coins, (40, 30))
        data = self.save.get_upgrades()
        owned = data["owned"]
        equipped = data["equipped"]
        slot_label = self.font.render("EQUIPPED (max 3)", True, (200, 200, 200))
        screen.blit(slot_label, (self.center_x - slot_label.get_width() // 2, 100))
        self.equipped_rects = []
        slot_w, slot_h = 200, 70
        total_w = 3 * slot_w + 2 * 20
        start_x = self.center_x - total_w // 2
        for i in range(3):
            x = start_x + i * (slot_w + 20)
            y = 140
            rect = pygame.Rect(x, y, slot_w, slot_h)
            self.equipped_rects.append(rect)
            pygame.draw.rect(screen, (40, 40, 70), rect, border_radius=8)
            pygame.draw.rect(screen, (100, 100, 180), rect, width=2, border_radius=8)
            upgrade_id = equipped[i]
            if upgrade_id:
                name = UPGRADES[upgrade_id]["name"]
                text = self.small_font.render(name, True, (255, 255, 255))
                screen.blit(text, text.get_rect(center=rect.center))

            else:
                text = self.small_font.render("Empty", True, (120, 120, 120))
                screen.blit(text, text.get_rect(center=rect.center))

        list_label = self.font.render("UPGRADES", True, (200, 200, 200))
        screen.blit(list_label, (self.center_x - list_label.get_width() // 2, 240))
        self.owned_rects = {}
        y = 280
        for upgrade_id, info in UPGRADES.items():
            rect = pygame.Rect(self.center_x - 220, y, 440, 52)
            self.owned_rects[upgrade_id] = rect
            is_owned = upgrade_id in owned
            is_equipped = upgrade_id in equipped
            bg = (30, 60, 30) if is_equipped else (30, 30, 50) if is_owned else (40, 25, 25)
            border = (80, 200, 80) if is_equipped else (80, 80, 140) if is_owned else (120, 60, 60)
            pygame.draw.rect(screen, bg, rect, border_radius=6)
            pygame.draw.rect(screen, border, rect, width=2, border_radius=6)
            name = self.small_font.render(info["name"], True, (255, 255, 255))
            desc = self.small_font.render(info["description"], True, (180, 180, 180))
            screen.blit(name, (rect.x + 15, rect.y + 8))
            screen.blit(desc, (rect.x + 15, rect.y + 28))

            if not is_owned:
                cost = self.small_font.render(f"{info['cost']} coins", True, (255, 215, 0))
                screen.blit(cost, (rect.right - cost.get_width() - 15, rect.y + 18))

            elif is_equipped:
                tag = self.small_font.render("EQUIPPED", True, (100, 255, 100))
                screen.blit(tag, (rect.right - tag.get_width() - 15, rect.y + 18))

            else:
                tag = self.small_font.render("OWNED", True, (150, 150, 255))
                screen.blit(tag, (rect.right - tag.get_width() - 15, rect.y + 18))

            y += 60

        self.back_btn.draw(screen)