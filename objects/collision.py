import math

def touching(a, b, tile_size, reach=0.6):
    return math.hypot(a.x - b.x, a.y - b.y) < tile_size * reach