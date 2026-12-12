import pygame
from ui.homescreen.button import Button
from ui.fonts import load_font
from backend.authentication.provider.google_oauth.auth import (
    sign_in_with_google,
    create_or_update_profile
)


class LoginScreen:
    def __init__(self, configs):
        self.sw = configs["screen_width"]
        self.center_x = self.sw // 2

        # Fonts
        self.title_font = load_font(configs["font_file"], 36)
        self.font = load_font(configs["font_file"], 18)
        self.small_font = load_font(configs["font_file"], 14)

        # Colors
        self.bg_color = (8, 8, 20)
        self.title_color = (255, 255, 0)

        # Buttons
        self.google_btn = Button(
            (self.center_x - 160, 320, 320, 55),
            "Sign in with Google",
            self.font,
            color=(66, 133, 244),
            hover_color=(90, 150, 255)
        )

        self.skip_btn = Button(
            (self.center_x - 100, 400, 200, 40),
            "Play as Guest",
            self.small_font,
            color=(40, 40, 60),
            hover_color=(70, 70, 100)
        )

        self.action = None  # "success", "guest", or None
        self.status_message = ""
        self.is_loading = False
        self.profile = None

    def handle_event(self, event):
        self.action = None

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_pos = event.pos

            if self.google_btn.is_clicked(mouse_pos, True) and not self.is_loading:
                self._start_google_login()

            elif self.skip_btn.is_clicked(mouse_pos, True) and not self.is_loading:
                self.action = "guest"

    def _start_google_login(self):
        self.is_loading = True
        self.status_message = "Opening browser..."

        # Run the login
        user = sign_in_with_google(timeout=90)

        if user:
            self.profile = create_or_update_profile(user)

            if self.profile:
                username = self.profile.get("username", "Player")
                self.status_message = f"Welcome, {username}!"
                self.action = "success"
            else:
                # Profile creation failed, but user is still logged in
                self.status_message = "Logged in, but profile could not be created."
                self.action = "success"
                self.profile = {
                    "username": getattr(user, "email", "Player").split("@")[0],
                    "avatar_url": None
                }
        else:
            self.status_message = "Login failed or timed out. Try again."

        self.is_loading = False

    def update(self, mouse_pos):
        if not self.is_loading:
            self.google_btn.update(mouse_pos)
            self.skip_btn.update(mouse_pos)

    def draw(self, screen):
        screen.fill(self.bg_color)

        # Title
        title = self.title_font.render("PAC-MAN", True, self.title_color)
        title_rect = title.get_rect(center=(self.center_x, 140))
        screen.blit(title, title_rect)

        # Subtitle
        subtitle = self.font.render("Create an Account", True, (200, 200, 200))
        subtitle_rect = subtitle.get_rect(center=(self.center_x, 200))
        screen.blit(subtitle, subtitle_rect)

        # Description
        desc1 = self.small_font.render("Sign in with Google to save your progress,", True, (150, 150, 150))
        desc2 = self.small_font.render("compete on the World Rank, and unlock cosmetics.", True, (150, 150, 150))
        screen.blit(desc1, desc1.get_rect(center=(self.center_x, 250)))
        screen.blit(desc2, desc2.get_rect(center=(self.center_x, 275)))

        # Buttons
        if not self.is_loading:
            self.google_btn.draw(screen)
            self.skip_btn.draw(screen)
        else:
            # Loading state
            loading = self.font.render("Waiting for Google login...", True, (255, 255, 100))
            screen.blit(loading, loading.get_rect(center=(self.center_x, 340)))

        # Status message
        if self.status_message:
            color = (100, 255, 100) if self.action == "success" else (255, 180, 80)
            msg = self.small_font.render(self.status_message, True, color)
            screen.blit(msg, msg.get_rect(center=(self.center_x, 480)))