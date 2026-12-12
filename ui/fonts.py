from functools import lru_cache
from pathlib import Path
import pygame

ROOT = Path(__file__).resolve().parent.parent

@lru_cache(maxsize=None)
def load_font(filename, size):
    path = ROOT / filename
    try:
        return pygame.font.Font(path, size)
    except (FileNotFoundError, OSError):
        print(f"Font not found at {path} - using pygame's default font instead")
        return pygame.font.Font(None, size + 8)