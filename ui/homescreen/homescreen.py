import pygame
from ui.homescreen.button import Button
from ui.fonts import load_font


class HomeScreen:
    def __init__(self, configs, save_data):
        self.save = save_data
        self.screen_width = configs["screen_width"]
        self.screen_height = configs["screen_height"]
        self.center_x = self.screen_width // 2

        # Fonts
        self.title_font = load_font(configs["font_file"], 42)
        self.button_font = load_font(configs["font_file"], 18)
        self.small_font = load_font(configs["font_file"], 14)

        # Colors
        self.bg_color = (0, 0, 0)
        self.title_color = (255, 255, 0)

        # Big Play button
        self.play_btn = Button(
            (self.center_x - 140, 240, 280, 60),
            "PLAY",
            self.button_font,
            color=(0, 150, 0),
            hover_color=(0, 200, 0)
        )

        # Grid buttons (2 rows × 3 columns)
        labels = [
            "Loadout", "Shop", "Customize",
            "Themes", "Levels", "World Rank"
        ]

        btn_w, btn_h = 180, 50
        gap_x, gap_y = 20, 18
        start_x = self.center_x - (3 * btn_w + 2 * gap_x) // 2
        start_y = 340

        self.grid_buttons = []
        for i, label in enumerate(labels):
            row = i // 3
            col = i % 3
            x = start_x + col * (btn_w + gap_x)
            y = start_y + row * (btn_h + gap_y)
            self.grid_buttons.append(
                Button((x, y, btn_w, btn_h), label, self.button_font)
            )

        # Quit button
        self.quit_btn = Button(
            (self.center_x - 100, 480, 200, 45),
            "QUIT",
            self.button_font,
            color=(130, 30, 30),
            hover_color=(190, 40, 40)
        )

        self.action = None

    def handle_event(self, event):
        self.action = None

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_pos = event.pos

            if self.play_btn.is_clicked(mouse_pos, True):
                self.action = "play"
            elif self.quit_btn.is_clicked(mouse_pos, True):
                self.action = "quit"
            else:
                for btn in self.grid_buttons:
                    if btn.is_clicked(mouse_pos, True):
                        self.action = btn.text.lower().replace(" ", "_")
                        break

    def update(self, mouse_pos):
        self.play_btn.update(mouse_pos)
        self.quit_btn.update(mouse_pos)
        for btn in self.grid_buttons:
            btn.update(mouse_pos)

    def draw(self, screen):
        screen.fill(self.bg_color)

        # Title
        title = self.title_font.render("PAC-MAN", True, self.title_color)
        title_rect = title.get_rect(center=(self.center_x, 130))
        screen.blit(title, title_rect)

        # Buttons
        self.play_btn.draw(screen)
        for btn in self.grid_buttons:
            btn.draw(screen)
        self.quit_btn.draw(screen)

        # Bottom info
        coins_text = self.small_font.render(f"Coins: {self.save.coins}", True, (255, 215, 0))
        high_text = self.small_font.render(f"High Score: {self.save.high_score}", True, (200, 200, 200))

        screen.blit(coins_text, (40, self.screen_height - 40))
        screen.blit(high_text, (self.screen_width - high_text.get_width() - 40, self.screen_height - 40))