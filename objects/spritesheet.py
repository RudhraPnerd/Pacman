from functools import lru_cache
from pathlib import Path
import pygame

ROOT = Path(__file__).resolve().parent.parent
SHEET_TILE = 32

@lru_cache(maxsize=None)
def load_spritesheet(filename):
    return pygame.image.load(ROOT / filename).convert_alpha()

def get_tile(sheet, col, row, size):
    rect = (col * SHEET_TILE, row * SHEET_TILE, SHEET_TILE, SHEET_TILE)
    return pygame.transform.smoothscale(sheet.subsurface(rect), (size, size))